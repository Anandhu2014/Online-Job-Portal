// sample JS to handle DOM actions (replace with real API calls)
  const jobs = [
    { id:1, title:'Senior Backend Engineer', meta:'Remote • ₹12L-22L • 4+ yrs', published:'2025-11-07', apps:24 },
    { id:2, title:'Product Designer', meta:'On-site • ₹8L-14L • 3+ yrs', published:'2025-10-20', apps:12 },
  ];
  function renderJobs(){
    const el = document.getElementById('jobsList');
    el.innerHTML = '';
    jobs.forEach(j=>{
      const node = document.createElement('div');
      node.className = 'card job-card mb-3';
      node.innerHTML = `
        <div class="card-body">
          <div class="d-flex justify-content-between">
            <div>
              <h6 class="mb-1">${j.title}</h6>
              <div class="small-muted">${j.meta} • ${j.apps} applications</div>
            </div>
            <div class="text-end">
              <div class="small-muted">Published: ${j.published}</div>
              <div class="mt-2">
                <button class="btn btn-sm btn-outline-secondary" onclick="editJob(${j.id})">Edit</button>
                <button class="btn btn-sm btn-danger" onclick="unpublish(${j.id})">Unpublish</button>
              </div>
            </div>
          </div>
        </div>`;
      el.appendChild(node);
    });
  }
  function editJob(id){ alert('Edit job ' + id); }
  function unpublish(id){ alert('Unpublish job ' + id); }
  function viewResume(name){ alert('Open resume viewer for ' + name); }
  function moveCandidate(name, to){ alert(name + ' -> ' + to); }

  document.getElementById('createJobForm').addEventListener('submit', function(e){
    e.preventDefault();
    const fd = new FormData(e.target);
    const title = fd.get('title');
    jobs.unshift({ id:Date.now(), title, meta:'', published: new Date().toISOString().slice(0,10), apps:0 });
    renderJobs();
    const modal = bootstrap.Modal.getInstance(document.getElementById('createJobModal'));
    modal.hide();
  });

  document.querySelectorAll('.pipeline-step').forEach(el=>{
    el.addEventListener('click', ()=> {
      document.querySelectorAll('.pipeline-step').forEach(x => x.classList.remove('active'));
      el.classList.add('active');
      // filter candidates by step -> add real filter logic
    });
  });

  renderJobs();


  const sidebar = document.querySelector('.sidebar');
  const overlay = document.querySelector('.sidebar-overlay');
  const toggleBtn = document.querySelector('.hamburger-btn');

  toggleBtn.addEventListener('click', () => {
        sidebar.classList.toggle('open');
        overlay.classList.toggle('active');
    });

  overlay.addEventListener('click', () => {
        sidebar.classList.remove('open');
        overlay.classList.remove('active');
    });

    

