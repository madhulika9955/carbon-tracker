// charts.js

// Initialize Dashboard Charts
function initDashboardCharts() {
  // Emission Sources Pie Chart
  const emissionSourcesCtx = document.getElementById('emissionSourcesChart');
  if (emissionSourcesCtx) {
    new Chart(emissionSourcesCtx.getContext('2d'), {
      type: 'pie',
      data: {
        labels: ['Electricity', 'Fuel', 'Transport', 'Waste', 'Supply Chain'],
        datasets: [{
          data: [45, 25, 15, 10, 5],
          backgroundColor: [
            '#10b981',
            '#3b82f6',
            '#f59e0b',
            '#ef4444',
            '#8b5cf6'
          ],
          borderColor: '#fff',
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { position: 'bottom' }
        }
      }
    });
  }

  // Trends Line Chart
  const trendsCtx = document.getElementById('trendsChart');
  if (trendsCtx) {
    new Chart(trendsCtx.getContext('2d'), {
      type: 'line',
      data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        datasets: [
          {
            label: '2024 Emissions (t)',
            data: [22.5, 21.8, 20.3, 19.6, 18.9, 19.2, 20.1, 19.8, 19.5, 18.7, 18.3, 18.2],
            borderColor: '#10b981',
            backgroundColor: 'rgba(16, 185, 129, 0.1)',
            fill: true,
            tension: 0.4,
            borderWidth: 3
          },
          {
            label: '2023 Emissions (t)',
            data: [25.8, 24.9, 23.7, 22.8, 22.1, 21.9, 22.5, 23.1, 22.8, 22.4, 21.9, 21.5],
            borderColor: '#6b7280',
            backgroundColor: 'rgba(107, 114, 128, 0.1)',
            fill: true,
            tension: 0.4,
            borderWidth: 2,
            borderDash: [5, 5]
          }
        ]
      },
      options: {
        responsive: true,
        scales: {
          y: { beginAtZero: false },
          x: { grid: { display: false } }
        },
        plugins: {
          legend: { position: 'bottom' }
        }
      }
    });
  }
}

// Initialize Reports Charts
function initReportsCharts() {
  // Monthly Trends Chart
  const monthlyTrendsCtx = document.getElementById('monthlyTrendsChart');
  if (monthlyTrendsCtx) {
    new Chart(monthlyTrendsCtx.getContext('2d'), {
      type: 'line',
      data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        datasets: [
          {
            label: '2024 Emissions (t)',
            data: [22.5, 21.8, 20.3, 19.6, 18.9, 19.2, 20.1, 19.8, 19.5, 18.7, 18.3, 18.2],
            borderColor: '#10b981',
            backgroundColor: 'rgba(16, 185, 129, 0.1)',
            fill: true,
            tension: 0.4,
            borderWidth: 3
          },
          {
            label: '2023 Emissions (t)',
            data: [25.8, 24.9, 23.7, 22.8, 22.1, 21.9, 22.5, 23.1, 22.8, 22.4, 21.9, 21.5],
            borderColor: '#6b7280',
            backgroundColor: 'rgba(107, 114, 128, 0.1)',
            fill: true,
            tension: 0.4,
            borderWidth: 2,
            borderDash: [5, 5]
          }
        ]
      },
      options: {
        responsive: true,
        scales: {
          y: { beginAtZero: false, title: { display: true, text: 'Emissions (t CO₂e)' } }
        },
        plugins: {
          legend: { position: 'top' }
        }
      }
    });
  }

  // Emission Sources Doughnut Chart
  const emissionSourcesCtx = document.getElementById('emissionSourcesChart');
  if (emissionSourcesCtx) {
    new Chart(emissionSourcesCtx.getContext('2d'), {
      type: 'doughnut',
      data: {
        labels: ['Energy', 'Fuel', 'Transport', 'Waste', 'Supply Chain'],
        datasets: [{
          data: [45.7, 24.9, 15.0, 7.5, 6.9],
          backgroundColor: [
            '#10b981',
            '#3b82f6',
            '#f59e0b',
            '#ef4444',
            '#8b5cf6'
          ],
          borderColor: '#fff',
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { position: 'bottom' }
        }
      }
    });
  }

  // Benchmark Bar Chart
  const benchmarkCtx = document.getElementById('benchmarkChart');
  if (benchmarkCtx) {
    new Chart(benchmarkCtx.getContext('2d'), {
      type: 'bar',
      data: {
        labels: ['Your Company', 'Industry Average', 'Best in Class', 'Regulatory Target'],
        datasets: [{
          label: 'Emissions Intensity (t/employee)',
          data: [0.45, 0.62, 0.32, 0.55],
          backgroundColor: ['#10b981', '#6b7280', '#3b82f6', '#f59e0b'],
          borderWidth: 1
        }]
      },
      options: {
        responsive: true,
        scales: {
          y: { beginAtZero: true }
        }
      }
    });
  }

  // Carbon Intensity Line Chart
  const intensityCtx = document.getElementById('intensityChart');
  if (intensityCtx) {
    new Chart(intensityCtx.getContext('2d'), {
      type: 'line',
      data: {
        labels: ['Q1 2023', 'Q2 2023', 'Q3 2023', 'Q4 2023', 'Q1 2024', 'Q2 2024', 'Q3 2024'],
        datasets: [{
          label: 'Carbon Intensity (t/employee)',
          data: [0.58, 0.55, 0.52, 0.49, 0.47, 0.46, 0.45],
          borderColor: '#10b981',
          backgroundColor: 'rgba(16, 185, 129, 0.1)',
          fill: true,
          tension: 0.4,
          borderWidth: 3
        }]
      },
      options: {
        responsive: true,
        scales: {
          y: { beginAtZero: false, title: { display: true, text: 't CO₂e/employee' } }
        }
      }
    });
  }
}

// Call appropriate init functions depending on page
document.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('emissionSourcesChart') && document.getElementById('trendsChart')) {
    initDashboardCharts();
  }
  if (document.getElementById('monthlyTrendsChart')) {
    initReportsCharts();
  }
});
