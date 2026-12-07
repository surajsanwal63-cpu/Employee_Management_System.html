<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Employee Management System</title>
<style>
  :root{--primary:#4f46e5;--primary-dark:#4338ca;--bg:#f1f5f9;--card:#fff;--text:#1e293b;--muted:#64748b;--danger:#dc2626;--border:#e2e8f0;}
  *{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',system-ui,sans-serif}
  body{background:var(--bg);color:var(--text)}
  button{cursor:pointer;border:none;border-radius:6px;padding:8px 14px;font-size:14px}
  .btn{background:var(--primary);color:#fff}.btn:hover{background:var(--primary-dark)}
  .btn-sm{padding:5px 10px;font-size:12px;margin-right:3px}
  .btn-edit{background:#0ea5e9;color:#fff}.btn-del{background:var(--danger);color:#fff}
  .btn-ok{background:#16a34a;color:#fff}.btn-light{background:#e2e8f0;color:var(--text)}
  input,select,textarea{width:100%;padding:9px;border:1px solid var(--border);border-radius:6px;font-size:14px;background:#fff}
  label{font-size:13px;color:var(--muted);display:block;margin-bottom:4px}

  #login{min-height:100vh;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#4f46e5,#7c3aed)}
  .login-box{background:#fff;padding:32px;border-radius:12px;width:340px;box-shadow:0 10px 30px rgba(0,0,0,.2)}
  .login-box h2{text-align:center;margin-bottom:6px;color:var(--primary)}
  .login-box p{text-align:center;font-size:12px;color:var(--muted);margin-bottom:18px}
  .login-box .field{margin-bottom:14px}.login-box button{width:100%}
  #loginErr{color:var(--danger);font-size:13px;text-align:center;margin-top:8px;min-height:18px}

  #app{display:none;min-height:100vh}
  .sidebar{position:fixed;left:0;top:0;bottom:0;width:220px;background:#1e1b4b;color:#c7d2fe;padding:20px 0;display:flex;flex-direction:column}
  .sidebar h1{font-size:18px;color:#fff;padding:0 20px 20px;border-bottom:1px solid #312e81}
  .nav a{display:block;padding:12px 20px;color:#c7d2fe;cursor:pointer;font-size:15px}
  .nav a:hover,.nav a.active{background:#312e81;color:#fff;border-left:3px solid #a5b4fc}
  .sidebar .logout{margin:auto 20px 0}
  .main{margin-left:220px;padding:24px}
  .topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;flex-wrap:wrap;gap:10px}
  .topbar h2{font-size:22px}
  .page{display:none}.page.active{display:block}

  .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;margin-bottom:24px}
  .stat{background:var(--card);padding:18px;border-radius:10px;border-left:5px solid var(--primary);box-shadow:0 1px 3px rgba(0,0,0,.08)}
  .stat .num{font-size:28px;font-weight:700}.stat .lbl{color:var(--muted);font-size:13px}
  .panel{background:var(--card);padding:18px;border-radius:10px;box-shadow:0 1px 3px rgba(0,0,0,.08);margin-bottom:20px}
  .panel h3{margin-bottom:12px;font-size:16px}
  .toolbar{display:flex;gap:10px;margin-bottom:14px;flex-wrap:wrap;align-items:center}
  .toolbar input,.toolbar select{max-width:260px}

  table{width:100%;border-collapse:collapse;font-size:14px}
  th,td{padding:10px;text-align:left;border-bottom:1px solid var(--border)}
  th{background:#f8fafc;color:var(--muted);font-weight:600}
  .table-wrap{overflow-x:auto}
  .badge{padding:3px 10px;border-radius:12px;font-size:12px;font-weight:600}
  .b-Present,.b-Approved,.b-Active{background:#dcfce7;color:#15803d}
  .b-Absent,.b-Rejected,.b-Inactive{background:#fee2e2;color:#b91c1c}
  .b-Leave,.b-Pending{background:#fef3c7;color:#b45309}
  .empty{text-align:center;color:var(--muted);padding:20px}
  .bar{height:10px;background:#e0e7ff;border-radius:6px;overflow:hidden;min-width:100px}
  .bar div{height:100%;background:var(--primary)}

  .overlay{position:fixed;inset:0;background:rgba(0,0,0,.5);display:none;align-items:center;justify-content:center;padding:16px;z-index:10}
  .overlay.show{display:flex}
  .modal{background:#fff;padding:24px;border-radius:12px;width:100%;max-width:480px;max-height:90vh;overflow:auto}
  .modal h3{margin-bottom:16px}
  .modal .field{margin-bottom:12px}
  .modal .row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
  .modal .actions{display:flex;justify-content:flex-end;gap:10px;margin-top:16px}

  @media(max-width:760px){
    .sidebar{position:static;width:100%;flex-direction:row;flex-wrap:wrap;padding:10px}
    .sidebar h1{border:none;padding:6px 10px;width:100%}
    .nav{display:flex;flex-wrap:wrap}.nav a{padding:8px 12px}
    .sidebar .logout{margin:0 0 0 auto}
    .main{margin-left:0;padding:14px}
  }
</style>
</head>
<body>

<!-- LOGIN -->
<div id="login">
  <div class="login-box">
    <h2>👔 Employee MS</h2>
    <p>Admin login (demo: admin / admin123)</p>
    <div class="field"><label>Username</label><input id="lu" value="admin"></div>
    <div class="field"><label>Password</label><input id="lp" type="password" value="admin123"></div>
    <button class="btn" onclick="login()">Login</button>
    <div id="loginErr"></div>
  </div>
</div>

<!-- APP -->
<div id="app">
  <aside class="sidebar">
    <h1>👔 Employee MS</h1>
    <nav class="nav">
      <a data-page="dashboard" class="active">📊 Dashboard</a>
      <a data-page="employees">🧑‍💼 Employees</a>
      <a data-page="departments">🏢 Departments</a>
      <a data-page="attendance">🗓️ Attendance</a>
      <a data-page="leaves">🌴 Leaves</a>
    </nav>
    <button class="btn-light logout" onclick="logout()">Logout</button>
  </aside>

  <main class="main">
    <!-- Dashboard -->
    <section id="dashboard" class="page active">
      <div class="topbar"><h2>Dashboard</h2><span id="today" style="color:var(--muted)"></span></div>
      <div class="stats">
        <div class="stat"><div class="num" id="sEmp">0</div><div class="lbl">Active Employees</div></div>
        <div class="stat" style="border-color:#0ea5e9"><div class="num" id="sDept">0</div><div class="lbl">Departments</div></div>
        <div class="stat" style="border-color:#16a34a"><div class="num" id="sPres">0</div><div class="lbl">Present Today</div></div>
        <div class="stat" style="border-color:#f59e0b"><div class="num" id="sPend">0</div><div class="lbl">Pending Leaves</div></div>
        <div class="stat" style="border-color:#db2777"><div class="num" id="sPay">₹0</div><div class="lbl">Monthly Payroll</div></div>
      </div>
      <div class="panel">
        <h3>Employees by Department</h3>
        <div class="table-wrap"><table>
          <thead><tr><th>Department</th><th>Employees</th><th>Share</th></tr></thead>
          <tbody id="deptStats"></tbody>
        </table></div>
      </div>
    </section>

    <!-- Employees -->
    <section id="employees" class="page">
      <div class="topbar"><h2>Employees</h2><button class="btn" onclick="openEmp()">+ Add Employee</button></div>
      <div class="panel">
        <div class="toolbar">
          <input id="searchEmp" placeholder="Search name / email / designation..." oninput="renderEmps()">
          <select id="filterDept" onchange="renderEmps()"></select>
          <button class="btn-light" onclick="exportCSV()">⬇ Export CSV</button>
        </div>
        <div class="table-wrap"><table>
          <thead><tr><th>ID</th><th>Name</th><th>Department</th><th>Designation</th><th>Salary (₹)</th><th>Joined</th><th>Status</th><th>Actions</th></tr></thead>
          <tbody id="empBody"></tbody>
        </table></div>
      </div>
    </section>

    <!-- Departments -->
    <section id="departments" class="page">
      <div class="topbar"><h2>Departments</h2><button class="btn" onclick="openDept()">+ Add Department</button></div>
      <div class="panel">
        <div class="table-wrap"><table>
          <thead><tr><th>ID</th><th>Name</th><th>Head</th><th>Employees</th><th>Actions</th></tr></thead>
          <tbody id="deptBody"></tbody>
        </table></div>
      </div>
    </section>

    <!-- Attendance -->
    <section id="attendance" class="page">
      <div class="topbar"><h2>Attendance</h2></div>
      <div class="panel">
        <div class="toolbar">
          <label style="margin:0">Date:</label>
          <input type="date" id="attDate" onchange="renderAtt()">
        </div>
        <div class="table-wrap"><table>
          <thead><tr><th>ID</th><th>Employee</th><th>Department</th><th>Status</th><th>Mark</th></tr></thead>
          <tbody id="attBody"></tbody>
        </table></div>
      </div>
    </section>

    <!-- Leaves -->
    <section id="leaves" class="page">
      <div class="topbar"><h2>Leave Requests</h2><button class="btn" onclick="openLeave()">+ Apply Leave</button></div>
      <div class="panel">
        <div class="table-wrap"><table>
          <thead><tr><th>ID</th><th>Employee</th><th>From</th><th>To</th><th>Days</th><th>Reason</th><th>Status</th><th>Actions</th></tr></thead>
          <tbody id="leaveBody"></tbody>
        </table></div>
      </div>
    </section>
  </main>
</div>

<!-- Employee Modal -->
<div class="overlay" id="mEmp"><div class="modal">
  <h3 id="mEmpTitle">Add Employee</h3>
  <input type="hidden" id="eId">
  <div class="field"><label>Full Name *</label><input id="eName"></div>
  <div class="row">
    <div class="field"><label>Email *</label><input id="eEmail" type="email"></div>
    <div class="field"><label>Phone *</label><input id="ePhone" maxlength="10"></div>
  </div>
  <div class="row">
    <div class="field"><label>Department *</label><select id="eDept"></select></div>
    <div class="field"><label>Designation *</label><input id="eDesig"></div>
  </div>
  <div class="row">
    <div class="field"><label>Salary (₹) *</label><input id="eSal" type="number" min="0"></div>
    <div class="field"><label>Joining Date *</label><input id="eJoin" type="date"></div>
  </div>
  <div class="field"><label>Status</label><select id="eStatus"><option>Active</option><option>Inactive</option></select></div>
  <div class="actions"><button class="btn-light" onclick="closeModal('mEmp')">Cancel</button><button class="btn" onclick="saveEmp()">Save</button></div>
</div></div>

<!-- Department Modal -->
<div class="overlay" id="mDept"><div class="modal">
  <h3 id="mDeptTitle">Add Department</h3>
  <input type="hidden" id="dId">
  <div class="field"><label>Department Name *</label><input id="dName"></div>
  <div class="field"><label>Department Head</label><input id="dHead"></div>
  <div class="actions"><button class="btn-light" onclick="closeModal('mDept')">Cancel</button><button class="btn" onclick="saveDept()">Save</button></div>
</div></div>

<!-- Leave Modal -->
<div class="overlay" id="mLeave"><div class="modal">
  <h3>Apply Leave</h3>
  <div class="field"><label>Employee *</label><select id="lEmp"></select></div>
  <div class="row">
    <div class="field"><label>From *</label><input id="lFrom" type="date"></div>
    <div class="field"><label>To *</label><input id="lTo" type="date"></div>
  </div>
  <div class="field"><label>Reason</label><textarea id="lReason" rows="2"></textarea></div>
  <div class="actions"><button class="btn-light" onclick="closeModal('mLeave')">Cancel</button><button class="btn" onclick="saveLeave()">Submit</button></div>
</div></div>

<script>
/* ---------- Storage ---------- */
const KEY='ems_data_v1';
let db=load();
const todayStr=()=>new Date().toISOString().slice(0,10);

function load(){
  try{const d=JSON.parse(localStorage.getItem(KEY)); if(d) return d;}catch(e){}
  return {
    departments:[
      {id:1,name:'Engineering',head:'Amit Singh'},
      {id:2,name:'HR',head:'Neha Gupta'},
      {id:3,name:'Sales',head:'Rohit Mehta'}
    ],
    employees:[
      {id:1,name:'Amit Singh',email:'amit@company.com',phone:'9876543210',deptId:1,desig:'Tech Lead',salary:90000,joined:'2020-03-15',status:'Active'},
      {id:2,name:'Neha Gupta',email:'neha@company.com',phone:'9123456780',deptId:2,desig:'HR Manager',salary:70000,joined:'2021-06-01',status:'Active'},
      {id:3,name:'Rohit Mehta',email:'rohit@company.com',phone:'9988776655',deptId:3,desig:'Sales Manager',salary:65000,joined:'2022-01-10',status:'Active'},
      {id:4,name:'Sana Khan',email:'sana@company.com',phone:'9871234560',deptId:1,desig:'Developer',salary:55000,joined:'2023-08-20',status:'Active'}
    ],
    attendance:{},   // { 'YYYY-MM-DD': { empId: 'Present'|'Absent'|'Leave' } }
    leaves:[],
    seq:{departments:4,employees:5,leaves:1}
  };
}
function save(){localStorage.setItem(KEY,JSON.stringify(db));}
function nextId(k){return db.seq[k]++;}

/* ---------- Helpers ---------- */
const $=id=>document.getElementById(id);
function esc(s){return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
const deptName=id=>(db.departments.find(d=>d.id===id)||{name:'(none)'}).name;
const empName=id=>(db.employees.find(e=>e.id===id)||{name:'(deleted)'}).name;
const openModal=id=>$(id).classList.add('show');
const closeModal=id=>$(id).classList.remove('show');
const phoneOk=p=>/^[6-9]\d{9}$/.test(p);
const emailOk=e=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
const inr=n=>'₹'+Number(n).toLocaleString('en-IN');

/* ---------- Login / Nav ---------- */
function login(){
  if($('lu').value.trim()==='admin'&&$('lp').value==='admin123'){sessionStorage.setItem('ems_login','1');showApp();}
  else $('loginErr').textContent='Wrong username or password';
}
function logout(){sessionStorage.removeItem('ems_login');location.reload();}
function showApp(){$('login').style.display='none';$('app').style.display='block';$('attDate').value=todayStr();renderAll();}
document.querySelectorAll('.nav a').forEach(a=>{
  a.onclick=()=>{
    document.querySelectorAll('.nav a').forEach(x=>x.classList.remove('active'));
    document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));
    a.classList.add('active');$(a.dataset.page).classList.add('active');renderAll();
  };
});

/* ---------- Dashboard ---------- */
function renderDashboard(){
  $('today').textContent=new Date().toDateString();
  const active=db.employees.filter(e=>e.status==='Active');
  $('sEmp').textContent=active.length;
  $('sDept').textContent=db.departments.length;
  const att=db.attendance[todayStr()]||{};
  $('sPres').textContent=Object.values(att).filter(v=>v==='Present').length;
  $('sPend').textContent=db.leaves.filter(l=>l.status==='Pending').length;
  $('sPay').textContent=inr(active.reduce((s,e)=>s+e.salary,0));
  const total=active.length||1;
  $('deptStats').innerHTML=db.departments.length?db.departments.map(d=>{
    const c=active.filter(e=>e.deptId===d.id).length;
    return `<tr><td>${esc(d.name)}</td><td>${c}</td><td><div class="bar"><div style="width:${c/total*100}%"></div></div></td></tr>`;
  }).join(''):'<tr><td colspan="3" class="empty">No departments</td></tr>';
}

/* ---------- Employees ---------- */
function renderEmps(){
  const sel=$('filterDept'),cur=sel.value;
  sel.innerHTML='<option value="">All Departments</option>'+db.departments.map(d=>`<option value="${d.id}">${esc(d.name)}</option>`).join('');
  sel.value=cur;
  const q=$('searchEmp').value.toLowerCase(),fd=sel.value;
  const list=db.employees.filter(e=>(e.name+e.email+e.desig).toLowerCase().includes(q)&&(!fd||e.deptId===+fd));
  $('empBody').innerHTML=list.length?list.map(e=>`
    <tr><td>${e.id}</td><td>${esc(e.name)}<br><small style="color:var(--muted)">${esc(e.email)}</small></td>
    <td>${esc(deptName(e.deptId))}</td><td>${esc(e.desig)}</td><td>${inr(e.salary)}</td><td>${esc(e.joined)}</td>
    <td><span class="badge b-${esc(e.status)}">${esc(e.status)}</span></td>
    <td><button class="btn-sm btn-edit" onclick="openEmp(${e.id})">Edit</button>
        <button class="btn-sm btn-del" onclick="delEmp(${e.id})">Delete</button></td></tr>`).join('')
    :'<tr><td colspan="8" class="empty">No employees found</td></tr>';
}
function openEmp(id){
  if(!db.departments.length) return alert('Please add a department first');
  const e=db.employees.find(x=>x.id===id);
  $('mEmpTitle').textContent=e?'Edit Employee':'Add Employee';
  $('eDept').innerHTML=db.departments.map(d=>`<option value="${d.id}">${esc(d.name)}</option>`).join('');
  $('eId').value=e?e.id:'';$('eName').value=e?e.name:'';$('eEmail').value=e?e.email:'';
  $('ePhone').value=e?e.phone:'';$('eDesig').value=e?e.desig:'';$('eSal').value=e?e.salary:'';
  $('eJoin').value=e?e.joined:todayStr();$('eStatus').value=e?e.status:'Active';
  if(e)$('eDept').value=e.deptId;
  openModal('mEmp');
}
function saveEmp(){
  const name=$('eName').value.trim(),email=$('eEmail').value.trim(),phone=$('ePhone').value.trim(),
        desig=$('eDesig').value.trim(),sal=$('eSal').value,join=$('eJoin').value;
  if(!name||!desig) return alert('Name and designation are required');
  if(!emailOk(email)) return alert('Enter a valid email');
  if(!phoneOk(phone)) return alert('Enter valid 10-digit phone number');
  if(sal===''||+sal<0) return alert('Enter valid salary');
  if(!join) return alert('Joining date is required');
  const id=+$('eId').value;
  if(db.employees.some(e=>e.id!==id&&e.email.toLowerCase()===email.toLowerCase())) return alert('Email already exists');
  const data={name,email,phone,deptId:+$('eDept').value,desig,salary:+sal,joined:join,status:$('eStatus').value};
  if(id)Object.assign(db.employees.find(e=>e.id===id),data);
  else db.employees.push({id:nextId('employees'),...data});
  save();closeModal('mEmp');renderAll();
}
function delEmp(id){
  if(!confirm('Delete this employee and their leave records?'))return;
  db.employees=db.employees.filter(e=>e.id!==id);
  db.leaves=db.leaves.filter(l=>l.empId!==id);
  Object.values(db.attendance).forEach(day=>delete day[id]);
  save();renderAll();
}
function exportCSV(){
  const rows=[['ID','Name','Email','Phone','Department','Designation','Salary','Joined','Status']].concat(
    db.employees.map(e=>[e.id,e.name,e.email,e.phone,deptName(e.deptId),e.desig,e.salary,e.joined,e.status]));
  const csv=rows.map(r=>r.map(c=>`"${String(c).replace(/"/g,'""')}"`).join(',')).join('\n');
  const l=document.createElement('a');
  l.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));
  l.download='employees.csv';l.click();
}

/* ---------- Departments ---------- */
function renderDepts(){
  $('deptBody').innerHTML=db.departments.length?db.departments.map(d=>`
    <tr><td>${d.id}</td><td>${esc(d.name)}</td><td>${esc(d.head)||'-'}</td>
    <td>${db.employees.filter(e=>e.deptId===d.id).length}</td>
    <td><button class="btn-sm btn-edit" onclick="openDept(${d.id})">Edit</button>
        <button class="btn-sm btn-del" onclick="delDept(${d.id})">Delete</button></td></tr>`).join('')
    :'<tr><td colspan="5" class="empty">No departments</td></tr>';
}
function openDept(id){
  const d=db.departments.find(x=>x.id===id);
  $('mDeptTitle').textContent=d?'Edit Department':'Add Department';
  $('dId').value=d?d.id:'';$('dName').value=d?d.name:'';$('dHead').value=d?d.head:'';
  openModal('mDept');
}
function saveDept(){
  const name=$('dName').value.trim();
  if(!name)return alert('Department name is required');
  const id=+$('dId').value;
  if(db.departments.some(d=>d.id!==id&&d.name.toLowerCase()===name.toLowerCase()))return alert('Department already exists');
  const data={name,head:$('dHead').value.trim()};
  if(id)Object.assign(db.departments.find(d=>d.id===id),data);
  else db.departments.push({id:nextId('departments'),...data});
  save();closeModal('mDept');renderAll();
}
function delDept(id){
  if(db.employees.some(e=>e.deptId===id))return alert('Cannot delete: employees are assigned to this department');
  if(!confirm('Delete this department?'))return;
  db.departments=db.departments.filter(d=>d.id!==id);
  save();renderAll();
}

/* ---------- Attendance ---------- */
function renderAtt(){
  const date=$('attDate').value||todayStr();
  const day=db.attendance[date]||{};
  const list=db.employees.filter(e=>e.status==='Active');
  $('attBody').innerHTML=list.length?list.map(e=>{
    const s=day[e.id];
    return `<tr><td>${e.id}</td><td>${esc(e.name)}</td><td>${esc(deptName(e.deptId))}</td>
    <td>${s?`<span class="badge b-${s}">$
