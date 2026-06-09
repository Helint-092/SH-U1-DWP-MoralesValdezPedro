function validateRegister(){
  const u = document.querySelector('input[name="username"]').value;
  const e = document.querySelector('input[name="email"]').value;
  const p = document.querySelector('input[name="password"]').value;
  const c = document.querySelector('input[name="confirm"]').value;
  if(u.length<3){ alert('Usuario mínimo 3 caracteres'); return false }
  if(!e.includes('@')){ alert('Email inválido'); return false }
  if(p.length<6){ alert('Contraseña mínima 6 caracteres'); return false }
  if(p!==c){ alert('Las contraseñas no coinciden'); return false }
  return true
}
