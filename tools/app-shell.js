  /* ---------- 应用外壳：状态栏配色 / 安装到桌面 / 离线缓存 ---------- */
  (function appShell(){
    const themeMeta = document.querySelector('meta[name="theme-color"]');
    const syncThemeColor = () => {
      if(!themeMeta) return;
      themeMeta.setAttribute('content',
        document.documentElement.getAttribute('data-theme')==='dark' ? '#0F1210' : '#F4F6F5');
    };
    syncThemeColor();
    new MutationObserver(syncThemeColor).observe(document.documentElement, { attributes:true, attributeFilter:['data-theme'] });

    const isStandalone = () =>
      (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
    if(isStandalone()) document.documentElement.setAttribute('data-standalone','');

    const row = $('installRow'), btn = $('btnInstall');
    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) ||
      (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    let deferred = null;
    if(row && !isStandalone() && isIOS) row.classList.remove('hidden');

    addEventListener('beforeinstallprompt', e => {
      e.preventDefault(); deferred = e;
      if(row && !isStandalone()) row.classList.remove('hidden');
    });
    if(btn) btn.addEventListener('click', async () => {
      if(!deferred){ toast(isIOS ? '点浏览器的「分享」→「添加到主屏幕」' : '在浏览器菜单里选「安装应用」'); return; }
      deferred.prompt();
      const res = await deferred.userChoice.catch(() => null);
      if(res && res.outcome === 'accepted'){ row && row.classList.add('hidden'); toast('已安装到桌面'); }
      deferred = null;
    });
    addEventListener('appinstalled', () => { if(row) row.classList.add('hidden'); deferred = null; });

    // https 或本机预览才注册离线缓存；file:// 直接跳过
    const swOK = location.protocol === 'https:' ||
      ['localhost','127.0.0.1','[::1]'].indexOf(location.hostname) >= 0;
    if(swOK && 'serviceWorker' in navigator){
      addEventListener('load', () => {
        navigator.serviceWorker.register('./sw.js', { scope:'./' }).catch(() => {});
      });
    }
