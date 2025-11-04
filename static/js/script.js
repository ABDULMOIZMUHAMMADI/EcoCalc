document.getElementById('grid-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const appliances = [];
    document.querySelectorAll('.appliance-checkbox:checked').forEach(cb => {
        const qty = cb.closest('.appliance-item').querySelector('.quantity').value;
        appliances.push({
            name: cb.dataset.name,
            power: parseFloat(cb.dataset.power),
            hours: parseFloat(cb.dataset.hours),
            quantity: parseInt(qty)
        });
    });
    
    fetch('/calculate_grid', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ appliances })
    })
    .then(res => res.json())
    .then(data => displayResults(data));
});

document.getElementById('solar-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const capacity = document.getElementById('capacity').value;
    const dailyUsage = document.getElementById('daily-usage').value;
    
    fetch('/calculate_solar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ capacity: parseFloat(capacity), daily_usage: parseFloat(dailyUsage) })
    })
    .then(res => res.json())
    .then(data => displaySolarResults(data));
});

function displayResults(data) {
    document.getElementById('results').style.display = 'block';
    // Populate results...
    // Then call chart functions
    drawCharts(data);
}

function displaySolarResults(data) {
    // Similar to above
}