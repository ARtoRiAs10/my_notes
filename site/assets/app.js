
const q=document.getElementById('q');
if(q){q.addEventListener('input',()=>{const v=q.value.toLowerCase();
document.querySelectorAll('[data-search]').forEach(el=>{el.style.display=el.dataset.search.includes(v)?'':'none';});});}
