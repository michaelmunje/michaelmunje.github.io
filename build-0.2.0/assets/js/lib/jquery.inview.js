
/* - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
 * Project:     cv - Modern CV, Resume and Portfolio website
 * Description: Modern CV, Resume and Portfolio website template. Easy customizable All-in-One-Page site with configurable builder.
 * Version:     0.2.0
 * Homepage:    https://github.com/tbaltrushaitis/cv
 * License:     MIT
 * - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
 */
!function(e){"function"==typeof define&&define.amd?define(["jquery"],e):"object"==typeof exports?module.exports=e(require("jquery")):e(jQuery)}(function(e){var t,i,n,o=[],l=document,r=window,f=l.documentElement;function a(){if(o.length){var n,a,d,h=0,c=e.map(o,function(e){var t=e.data.selector,i=e.$element;return t?i.find(t):i});for(t=t||((d={height:r.innerHeight,width:r.innerWidth}).height||!(n=l.compatMode)&&e.support.boxModel||(d={height:(a="CSS1Compat"===n?f:l.body).clientHeight,width:a.clientWidth}),d),i=i||{top:r.pageYOffset||f.scrollTop||l.body.scrollTop,left:r.pageXOffset||f.scrollLeft||l.body.scrollLeft};h<o.length;h++)if(e.contains(f,c[h][0])){var s=e(c[h]),u={height:s[0].offsetHeight,width:s[0].offsetWidth},g=s.offset(),p=s.data("inview");if(!i||!t)return;g.top+u.height>i.top&&g.top<i.top+t.height&&g.left+u.width>i.left&&g.left<i.left+t.width?p||s.data("inview",!0).trigger("inview",[!0]):p&&s.data("inview",!1).trigger("inview",[!1])}}}e.event.special.inview={add:function(t){o.push({data:t,$element:e(this),element:this}),!n&&o.length&&(n=setInterval(a,250))},remove:function(e){for(var t=0;t<o.length;t++){var i=o[t];if(i.element===this&&i.data.guid===e.guid){o.splice(t,1);break}}o.length||(clearInterval(n),n=null)}},e(r).bind("scroll resize scrollstop",function(){t=i=null}),!f.addEventListener&&f.attachEvent&&f.attachEvent("onfocusin",function(){i=null})});
/* - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
 * Package:  cv@0.1.5
 * Build:    production-b
 * Compiled: 2019-02-15T18:17:19
 * Commit:   f8d9613295cf36f8879e2e58c5c53891619f5ada
 * - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
    ______     __    ____   ___  ____ _____ _____ ___  _     ___ ___
   / ___\ \   / /_  |  _ \ / _ \|  _ \_   _|  ___/ _ \| |   |_ _/ _ \
  | |    \ \ / /| |_| |_) | | | | |_) || | | |_ | | | | |    | | | | |
  | |___  \ V /_   _|  __/| |_| |  _ < | | |  _|| |_| | |___ | | |_| |
   \____|  \_/  |_| |_|    \___/|_| \_\|_| |_|   \___/|_____|___\___/

 * - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
**/
