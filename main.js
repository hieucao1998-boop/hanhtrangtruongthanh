(function(){
  var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
  if(!btn||!nav)return;
  btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Đóng menu':'Mở menu');});
  nav.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');btn.setAttribute('aria-expanded','false');});});
})();

// Đếm sự kiện cho GoatCounter: tải PDF, bấm gọi số khẩn cấp, mở mục sổ tay từ trang chủ.
(function(){
  function send(path,title){
    if(window.goatcounter&&window.goatcounter.count){window.goatcounter.count({path:path,title:title,event:true});}
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
    var h=a.getAttribute('href');
    if(/\.pdf$/i.test(h)) send('tai-pdf-so-tay','Tải PDF sổ tay');
    else if(h.indexOf('tel:')===0) send('goi-'+h.slice(4),'Bấm gọi '+h.slice(4));
    else if(/so-tay\.html#(muc|trang)-/.test(h)) send('mo-'+h.split('#')[1],'Mở '+h.split('#')[1]);
  });
})();
