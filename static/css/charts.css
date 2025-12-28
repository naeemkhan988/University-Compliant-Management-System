function initDeptChart(data) {
    const ctx = document.getElementById('deptChart');
    if (!ctx) return;
    
    const labels = Object.keys(data);
    const values = Object.values(data);
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Complaints by Department',
                data: values,
                backgroundColor: '#FF6600',
                borderColor: '#FF8833',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: '#fff' }
                }
            },
            scales: {
                y: {
                    tint: { color: '#555' },
                    grid: { color: '#333' }
                },
                x: {
                    tint: { color: '#555' },
                    grid: { color: '#333' }
                }
            }
        }
    });
}

function initStatusChart(data) {
    const ctx = document.getElementById('statusChart');
    if (!ctx) return;
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: Object.keys(data),
            datasets: [{
                data: Object.values(data),
                backgroundColor: ['#ffaa00', '#0099ff', '#00cc66', '#ff4444'],
                borderColor: '#1a1a1a',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: '#fff' }
                }
            }
        }
    });
}