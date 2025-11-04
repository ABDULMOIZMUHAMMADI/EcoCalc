function drawCharts(data) {
    // Bar chart for Grid vs Solar
    const ctx = document.getElementById('energy-chart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Grid', 'Solar'],
            datasets: [{
                label: 'Energy (kWh/month)',
                data: [data.monthly_energy, data.monthly_energy * 0.95],  // Approx solar
                backgroundColor: ['#ff6384', '#36a2eb']
            }]
        }
    });
    
    // Pie chart for appliances
    const pieCtx = document.getElementById('appliance-pie').getContext('2d');
    new Chart(pieCtx, {
        type: 'pie',
        data: {
            labels: data.appliance_data.map(a => a.name),
            datasets: [{
                data: data.appliance_data.map(a => a.energy),
                backgroundColor: ['#ff6384', '#36a2eb', '#cc65fe', '#ffce56']
            }]
        }
    });
}