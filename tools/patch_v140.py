#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""random-picker v1.3.0 -> v1.4.0 补丁：奖项层级支持手动指定本次抽取档位。

用法：python3 patch_v140.py <基线 random-picker.html> <输出 random-picker.html>
仅标准库、无网络。先校验基线 sha256，再逐处精确字符串替换（每处断言命中次数，
不符立即报错退出），二进制读写，保证输出 UTF-8 无 BOM、纯 LF、未改动区域字节级不变。
"""
import hashlib
import sys

BASE_SHA256 = "586e4b3a4f7db1df6d9dec2169ee41e29bb5bfa3ccc2ac6bf9ecad54fa4da06f"
BASE_BYTES = 228750

# (锚点原文, 替换后文本, 预期命中次数)
EDITS = [
    # ---- E1 CSS：本次抽下拉 + 弹层统计样式 ----
    (
        ".rp-prize-tip { margin: var(--ui-space-8) 0 0; font-size: var(--ui-fs-caption); color: var(--ui-ink-3); }",
        ".rp-prize-tip { margin: var(--ui-space-8) 0 0; font-size: var(--ui-fs-caption); color: var(--ui-ink-3); }\n"
        "/* ---------- 本次抽：手动指定档位 ---------- */\n"
        ".rp-prize-pick { width: auto; max-width: 62%; flex: none; padding: var(--ui-space-8) var(--ui-space-12); }\n"
        ".rp-prize-stats { display: flex; flex-direction: column; gap: 2px; margin: var(--ui-space-8) 0 0; font-size: var(--ui-fs-caption); color: var(--ui-ink-3); }\n"
        ".rp-prize-stat { line-height: 1.5; }",
        1,
    ),
    # ---- E2 设置卡：新增「本次抽」行 ----
    (
        '''        <div class="rp-setting" id="prizeRow">
          <span>奖项层级</span>
          <button class="sc-btn-ghost rp-mini-btn" id="btnPrize" type="button">未设置</button>
        </div>''',
        '''        <div class="rp-setting" id="prizeRow">
          <span>奖项层级</span>
          <button class="sc-btn-ghost rp-mini-btn" id="btnPrize" type="button">未设置</button>
        </div>
        <div class="rp-setting hidden" id="prizePickRow">
          <span>本次抽</span>
          <select class="sc-input rp-prize-pick" id="prizePick" aria-label="选择本次抽取的奖项"></select>
        </div>''',
        1,
    ),
    # ---- E3 奖项弹层：说明文案 + 统计块 ----
    (
        "      <p>按奖项顺序抽，抽满一个自动进入下一个；全部清除则不启用奖项</p>",
        "      <p>默认按顺序自动进档；也可在抽奖设置「本次抽」里指定这一轮抽哪一档；全部清除则不启用奖项</p>\n"
        '      <div class="rp-prize-stats" id="prizeStats" aria-label="各奖项名额统计"></div>',
        1,
    ),
    # ---- E4 state：新增 prizeSel ----
    (
        "    prizes:[], prizeLeft:[], prizeIdx:0, filter:''",
        "    prizes:[], prizeLeft:[], prizeIdx:0, prizeSel:'auto', filter:''",
        1,
    ),
    # ---- E5 syncModeRows：同步「本次抽」行显隐 ----
    (
        "    $('prizeRow').classList.toggle('hidden', !lottery);",
        "    $('prizeRow').classList.toggle('hidden', !lottery);\n"
        "    $('prizePickRow').classList.toggle('hidden', !(lottery && state.prizes.length));",
        1,
    ),
    # ---- E6 updateHint：角标区分手动档 / 不分奖项 / 已抽完 ----
    (
        '''    if(prizeActive()){
      const cur = curPrize();
      $('stageBadge').textContent = cur ? (cur.name + ' · 剩 ' + cur.left + ' 名') : '奖项已抽完';
    }else{''',
        '''    if(prizeActive()){
      const cur = curPrize();
      $('stageBadge').textContent = cur
        ? (cur.left > 0 ? (cur.name + ' · 剩 ' + cur.left + ' 名') : (cur.name + ' · 已抽完'))
        : (state.prizeSel === 'none' ? ('不分奖项 · 候选 ' + n + ' 项') : '奖项已抽完');
    }else{''',
        1,
    ),
    # ---- E7 stopRoll：手动档抽完不再播报进档，自动指针仍保持一致 ----
    (
        '''      if(state.prizeLeft[pz.i] === 0){
        const next = state.prizeLeft.findIndex(n=>n > 0);
        if(next > -1){
          state.prizeIdx = next;
          toast('「' + prizeName + '」抽完，进入「' + state.prizes[next].name + '」');
        }else{
          state.prizeIdx = state.prizes.length;
          toast('所有奖项都抽完了');
        }
      }''',
        '''      if(state.prizeLeft[pz.i] === 0){
        const next = state.prizeLeft.findIndex(n=>n > 0);
        state.prizeIdx = next > -1 ? next : state.prizes.length;
        if(typeof state.prizeSel === 'number'){
          toast('「' + prizeName + '」已抽完，换一档或选「不分奖项」');
        }else if(next > -1){
          toast('「' + prizeName + '」抽完，进入「' + state.prizes[next].name + '」');
        }else{
          toast('所有奖项都抽完了');
        }
      }''',
        1,
    ),
    # ---- E8 startDraw：手动选档优先；名额已尽给明确提示 ----
    (
        '''    const cur = prizeActive() ? curPrize() : null;
    if(prizeActive() && !cur){
      toast('所有奖项都抽完了，改奖项或清除奖项后再抽');
      return;
    }''',
        '''    const cur = prizeActive() && state.prizeSel !== 'none' ? curPrize() : null;
    if(prizeActive() && state.prizeSel !== 'none' && !cur){
      toast('所有奖项都抽完了，改奖项或清除奖项后再抽');
      return;
    }
    if(cur && cur.left <= 0){
      toast('「' + cur.name + '」名额已抽完，换一档或选「不分奖项」');
      return;
    }''',
        1,
    ),
    # ---- E9 curPrize：按 prizeSel 取档 ----
    (
        '''  const curPrize = () => state.prizes[state.prizeIdx]
    ? { i:state.prizeIdx, name:state.prizes[state.prizeIdx].name, left:state.prizeLeft[state.prizeIdx] || 0 }
    : null;''',
        '''  const curPrize = () => {
    if(state.prizeSel === 'none') return null;
    const i = typeof state.prizeSel === 'number' ? state.prizeSel : state.prizeIdx;
    return state.prizes[i]
      ? { i, name:state.prizes[i].name, left:state.prizeLeft[i] || 0 }
      : null;
  };''',
        1,
    ),
    # ---- E10 savePrize：增量持久化 sel ----
    (
        "      localStorage.setItem(STORAGE.prize, JSON.stringify({ prizes:state.prizes, left:state.prizeLeft, idx:state.prizeIdx }));",
        "      localStorage.setItem(STORAGE.prize, JSON.stringify({ prizes:state.prizes, left:state.prizeLeft, idx:state.prizeIdx, sel:state.prizeSel }));",
        1,
    ),
    # ---- E11 syncPrizeBadge：按钮文案区分模式，并刷新「本次抽」 ----
    (
        '''  function syncPrizeBadge(){
    const row = $('prizeRow'), btn = $('btnPrize');
    if(!state.prizes.length){
      btn.textContent = '未设置';
      btn.removeAttribute('title');
      updateHint();
      return;
    }
    const total = state.prizes.reduce((s,p)=>s + (p.quota || 0), 0);
    const left = state.prizeLeft.reduce((s,n)=>s + n, 0);
    const cur = curPrize();
    btn.textContent = left ? (cur ? cur.name + ' · 剩 ' + cur.left + ' 名' : '剩 ' + left + ' 名') : '已全部抽完';
    btn.title = state.prizes.length + ' 个奖项 · 共 ' + total + ' 名';
    updateHint();
  }''',
        '''  function syncPrizeBadge(){
    const row = $('prizeRow'), btn = $('btnPrize');
    if(!state.prizes.length){
      btn.textContent = '未设置';
      btn.removeAttribute('title');
      syncPrizePick();
      updateHint();
      return;
    }
    const total = state.prizes.reduce((s,p)=>s + (p.quota || 0), 0);
    const left = state.prizeLeft.reduce((s,n)=>s + n, 0);
    const cur = curPrize();
    btn.textContent = state.prizeSel === 'none'
      ? ('不分奖项 · 奖池剩 ' + left + ' 名')
      : (cur
        ? (cur.left > 0 ? cur.name + ' · 剩 ' + cur.left + ' 名' : cur.name + ' · 已抽完')
        : (left ? '剩 ' + left + ' 名' : '已全部抽完'));
    btn.title = state.prizes.length + ' 个奖项 · 共 ' + total + ' 名';
    syncPrizePick();
    updateHint();
  }''',
        1,
    ),
    # ---- E12 新增 syncPrizePick / renderPrizeStats ----
    (
        "  let prizeDraft = [];",
        '''  function syncPrizePick(){
    const row = $('prizePickRow'), sel = $('prizePick');
    row.classList.toggle('hidden', !(state.mode === 'lottery' && state.prizes.length > 0));
    if(!state.prizes.length) return;
    const opts = [
      '<option value="auto">自动 · 按顺序进档</option>',
      '<option value="none">不分奖项 · 普通抽取</option>'
    ].concat(state.prizes.map((p,i)=>{
      const left = state.prizeLeft[i] || 0;
      return '<option value="' + i + '">' + esc(p.name) + (left > 0
        ? ' · 剩 ' + left + ' / ' + (p.quota || 1) + ' 名'
        : ' · 已抽完') + '</option>';
    }));
    sel.innerHTML = opts.join('');
    const want = String(state.prizeSel);
    sel.value = want;
    if(sel.value !== want){ state.prizeSel = 'auto'; sel.value = 'auto'; }
  }
  function renderPrizeStats(){
    const box = $('prizeStats');
    if(!state.prizes.length){ box.innerHTML = ''; return; }
    box.innerHTML = state.prizes.map((p,i)=>{
      const left = state.prizeLeft[i] || 0, drawn = Math.max(0, (p.quota || 1) - left);
      return '<div class="rp-prize-stat">' + esc(p.name) + '：共 ' + (p.quota || 1) + ' 名 · 已抽 ' + drawn + ' · 剩 ' + left + '</div>';
    }).join('');
  }
  let prizeDraft = [];''',
        1,
    ),
    # ---- E13 openPrize：渲染统计 ----
    (
        '''    renderPrizeRows();
    $('prizeScrim').classList.add('open');''',
        '''    renderPrizeRows(); renderPrizeStats();
    $('prizeScrim').classList.add('open');''',
        1,
    ),
    # ---- E14 applyPrize：档位重排后手动选择复位为自动 ----
    (
        '''    state.prizeLeft = list.map(p=>p.quota);
    state.prizeIdx = 0;''',
        '''    state.prizeLeft = list.map(p=>p.quota);
    state.prizeIdx = 0;
    state.prizeSel = 'auto';''',
        1,
    ),
    # ---- E15 清除奖项：复位选择 ----
    (
        "    prizeDraft = []; state.prizes = []; state.prizeLeft = []; state.prizeIdx = 0;",
        "    prizeDraft = []; state.prizes = []; state.prizeLeft = []; state.prizeIdx = 0; state.prizeSel = 'auto';",
        1,
    ),
    # ---- E16 「本次抽」change 监听 ----
    (
        "  $('prizeScrim').addEventListener('click',e=>{ if(e.target === $('prizeScrim')) closePrize(); })",
        '''  $('prizeScrim').addEventListener('click',e=>{ if(e.target === $('prizeScrim')) closePrize(); });
  $('prizePick').addEventListener('change',()=>{
    const v = $('prizePick').value;
    if(v === 'auto' || v === 'none') state.prizeSel = v;
    else state.prizeSel = Math.max(0, Math.min(state.prizes.length - 1, parseInt(v, 10) || 0));
    savePrize(); syncPrizeBadge();
    toast(state.prizeSel === 'auto' ? '本次抽：自动按顺序进档'
      : (state.prizeSel === 'none' ? '本次抽：不分奖项'
      : '本次抽：「' + state.prizes[state.prizeSel].name + '」'));
  });''',
        1,
    ),
    # ---- E17 启动加载：兼容读取 sel（老数据无此字段则保持 auto） ----
    (
        "      state.prizeIdx = Math.max(0, Math.min(state.prizes.length, Number(pz.idx)||0));",
        '''      state.prizeIdx = Math.max(0, Math.min(state.prizes.length, Number(pz.idx)||0));
      if(pz.sel === 'auto' || pz.sel === 'none') state.prizeSel = pz.sel;
      else if(typeof pz.sel === 'number' && pz.sel >= 0 && pz.sel < state.prizes.length) state.prizeSel = pz.sel;''',
        1,
    ),
    # ---- E18 快捷键：焦点在下拉时不劫按键 ----
    (
        "    if(t && (t.tagName==='INPUT' || t.tagName==='TEXTAREA' || t.isContentEditable)) return;",
        "    if(t && (t.tagName==='INPUT' || t.tagName==='TEXTAREA' || t.tagName==='SELECT' || t.isContentEditable)) return;",
        1,
    ),
]


def main():
    if len(sys.argv) != 3:
        sys.exit("用法: python3 patch_v140.py <输入 random-picker.html> <输出 random-picker.html>")
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, "rb") as f:
        data = f.read()
    if len(data) != BASE_BYTES:
        sys.exit("基线字节数不符: %d (预期 %d)" % (len(data), BASE_BYTES))
    digest = hashlib.sha256(data).hexdigest()
    if digest != BASE_SHA256:
        sys.exit("基线 sha256 不符: %s" % digest)
    text = data.decode("utf-8")
    if text.startswith(chr(0xFEFF)):
        sys.exit("基线含 BOM")
    if chr(13) in text:
        sys.exit("基线含 CR，非纯 LF")

    for i, (old, new, want) in enumerate(EDITS, 1):
        got = text.count(old)
        if got != want:
            sys.exit("E%d 锚点命中 %d 次（预期 %d）：%r..." % (i, got, want, old[:70]))
        text = text.replace(old, new)

    out = text.encode("utf-8")
    with open(dst, "wb") as f:
        f.write(out)
    print("OK v1.4.0")
    print("sha256:", hashlib.sha256(out).hexdigest())
    print("bytes:", len(out))


if __name__ == "__main__":
    main()
