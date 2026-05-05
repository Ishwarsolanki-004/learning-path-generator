document.getElementById('learningForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    // Get values
    const name = document.getElementById('name').value.trim();
    const goal = document.getElementById('goal').value.trim();
    const experience = document.getElementById('experience').value;
    const hours = document.getElementById('hours').value;
    const timeline = document.getElementById('timeline').value;

    // Get selected skills
    const skills = [];
    document.querySelectorAll('.skill-checkbox input:checked').forEach(cb => {
        skills.push(cb.value);
    });

    // Get learning style
    const styleEl = document.querySelector('input[name="style"]:checked');
    const style = styleEl ? styleEl.value : 'visual';

    if (!goal) {
        alert('Please enter your career goal!');
        return;
    }

    // Show loading state
    document.getElementById('btnText').classList.add('hidden');
    document.getElementById('btnLoading').classList.remove('hidden');
    document.querySelector('.btn-generate').disabled = true;

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, goal, experience, hours_per_day: hours, timeline, skills, style })
        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
            return;
        }

        displayResult(data);

    } catch (error) {
        alert('Something went wrong. Please try again.');
        console.error(error);
    } finally {
        document.getElementById('btnText').classList.remove('hidden');
        document.getElementById('btnLoading').classList.add('hidden');
        document.querySelector('.btn-generate').disabled = false;
    }
});


function displayResult(data) {
    // Hide form, show result
    document.getElementById('formSection').classList.add('hidden');
    const resultSection = document.getElementById('resultSection');
    resultSection.classList.remove('hidden');

    // Summary
    const initials = data.user_name.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2);
    document.getElementById('userAvatar').textContent = initials || '👤';
    document.getElementById('userName').textContent = `Hi, ${data.user_name}! 👋`;
    document.getElementById('userGoal').textContent = `Goal: ${data.goal}`;
    document.getElementById('dailyCommit').textContent = data.daily_commitment;
    document.getElementById('targetTimeline').textContent = data.estimated_completion;

    // Render phases
    const container = document.getElementById('phasesContainer');
    container.innerHTML = '';

    data.phases.forEach(phase => {
        const card = document.createElement('div');
        card.className = 'phase-card';

        // Topics HTML
        const topicsHtml = phase.topics && phase.topics.length > 0
            ? `<div class="phase-section-title">Topics to Cover</div>
               <div class="topics-list">
                 ${phase.topics.map(t => `<span class="topic-tag">${t}</span>`).join('')}
               </div>`
            : '';

        // Resources HTML
        const resourcesHtml = phase.resources && phase.resources.length > 0
            ? `<div class="phase-section-title">Recommended Resources</div>
               <div class="resource-list">
                 ${phase.resources.map(r => `
                   <div class="resource-item">
                     <span class="resource-type">${r.type}</span>
                     <span class="resource-title">${r.title}</span>
                     <a href="${r.link}" target="_blank" class="resource-link">Visit →</a>
                   </div>`).join('')}
               </div>`
            : '';

        // Projects HTML
        const projectsHtml = phase.projects && phase.projects.length > 0
            ? `<div class="phase-section-title">Practice Projects</div>
               <div class="projects-list">
                 ${phase.projects.map(p => `<div class="project-item">${p}</div>`).join('')}
               </div>`
            : '';

        card.innerHTML = `
            <div class="phase-header">
                <div class="phase-badge">P${phase.phase_number}</div>
                <div class="phase-info">
                    <h3>${phase.title}</h3>
                </div>
                <span class="phase-duration">⏱️ ${phase.duration}</span>
            </div>
            <p class="phase-desc">${phase.description}</p>
            ${topicsHtml}
            ${resourcesHtml}
            ${projectsHtml}
        `;

        container.appendChild(card);
    });

    // Tips
    const tipsList = document.getElementById('tipsList');
    tipsList.innerHTML = '';
    (data.tips || []).forEach(tip => {
        const li = document.createElement('li');
        li.textContent = tip;
        tipsList.appendChild(li);
    });

    // Scroll to result
    resultSection.scrollIntoView({ behavior: 'smooth' });
}


function resetForm() {
    document.getElementById('resultSection').classList.add('hidden');
    document.getElementById('formSection').classList.remove('hidden');
    document.getElementById('learningForm').reset();
    document.querySelectorAll('.skill-checkbox input').forEach(cb => cb.checked = false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
