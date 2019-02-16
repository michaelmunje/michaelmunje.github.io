
/* - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
 * Project:     cv - Modern CV, Resume and Portfolio website
 * Description: Modern CV, Resume and Portfolio website template. Easy customizable All-in-One-Page site with configurable builder.
 * Version:     0.2.0
 * Homepage:    https://github.com/tbaltrushaitis/cv
 * License:     MIT
 * - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - *
 */
"use strict";window.jQuery(e=>{let n=Object.assign({},{selector:"div",inclass:"",outclass:""}),t=t=>{let o=Object.assign({},n||{},t||{});new window.Waypoint.Inview({element:e(o.selector),enter:function(e){this.element.removeClass(o.outclass).addClass(o.inclass)},entered:function(e){},exit:function(e){},exited:function(e){this.element.removeClass(o.inclass).addClass(o.outclass)},offset:o.offset||"-50%"})};!function(){let n=window.location.origin+"/data/";fetch(n+"animations.json").then(function(e){return e.status>=200&&e.status<300?Promise.resolve(e):(console.warn("Looks like there was a problem. Status Code: "+e.status),Promise.reject(new Error(e.statusText)))}).then(function(e){let n=e.headers.get("content-type");if(n&&n.includes("application/json"))return e.json();if(n&&n.includes("text/plain"))return JSON.parse(e);throw new TypeError("Oops, we haven't got JSON!")}).then(function(e){return Promise.resolve(e.animations)}).catch(function(e){return console.warn("Failed to fetch DATA: [",e,"]"),Promise.reject(e)}).then(function(n){return Promise.resolve(n).then(function(n){return new Promise(function(o,s){return e.each(n,function(e,n){t(n)}),o()})})}).catch(function(e){return console.warn("Failed to Enable Animations: [",e,"]"),Promise.resolve()}).then(function(){console.info("ANIMATIONS ENABLED")})}(),e.noty.defaults={layout:"topRight",theme:"defaultTheme",type:"success",text:"",dismissQueue:!0,force:!1,maxVisible:8,template:'<div class="noty_message"><span class="noty_text"></span><div class="noty_close"></div></div>',timeout:5e3,progressBar:!0,buttons:!1,animation:{open:{height:"toggle"},close:"animated flipOutY",easing:"swing",speed:500},closeWith:["click"],modal:!1,killer:!1,callback:{onShow:function(){},afterShow:function(){},onClose:function(){},afterClose:function(){},onCloseClick:function(){}}},e(window).on("load",function(){console.log("SETTING UP CONTACTS"),e('[name="contact-cell"]').html(atob("KzM4MCg2NykgNzgtemVyby0zMS0xOA==")),e('[name="contact-email"]').prop("href",atob("bWFpbHRvOnRiYWx0cnVzaGFpdGlzQGdtYWlsLmNvbQ=="))}),e(window).on("load",function(){}),e(window).ready(function(){console.log("WINDOW___READY")}),e(document).ready(function(){console.log("DOCUMENT___READY")}),e(window).on("load",function(){console.log("WINDOW___LOAD")})});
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
