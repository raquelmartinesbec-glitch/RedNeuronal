// Configuración de gráficas con Chart.js
document.addEventListener('DOMContentLoaded', function() {
    // Gráfica de distribución por edad
    const edadCtx = document.getElementById('chartEdad');
    if (edadCtx && typeof mediasEdad !== 'undefined') {
        new Chart(edadCtx, {
            type: 'bar',
            data: {
                labels: Object.keys(mediasEdad),
                datasets: [{
                    label: 'Puntaje Promedio HTKS por Edad',
                    data: Object.values(mediasEdad),
                    backgroundColor: 'rgba(42, 82, 152, 0.7)',
                    borderColor: 'rgba(42, 82, 152, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Puntaje HTKS'
                        }
                    },
                    x: {
                        title: {
                            display: true,
                            text: 'Edad (años)'
                        }
                    }
                },
                plugins: {
                    legend: {
                        display: true,
                        position: 'top'
                    }
                }
            }
        });
    }

    // Gráfica de distribución por género
    const generoCtx = document.getElementById('chartGenero');
    if (generoCtx && typeof mediasGenero !== 'undefined') {
        new Chart(generoCtx, {
            type: 'pie',
            data: {
                labels: Object.keys(mediasGenero),
                datasets: [{
                    label: 'Puntaje Promedio por Género',
                    data: Object.values(mediasGenero),
                    backgroundColor: [
                        'rgba(54, 162, 235, 0.7)',
                        'rgba(255, 99, 132, 0.7)'
                    ],
                    borderColor: [
                        'rgba(54, 162, 235, 1)',
                        'rgba(255, 99, 132, 1)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    },
                    title: {
                        display: true,
                        text: 'Distribución por Género'
                    }
                }
            }
        });
    }

    // Gráfica de distribución por nivel socioeconómico
    const nivelCtx = document.getElementById('chartNivel');
    if (nivelCtx && typeof mediasNivel !== 'undefined') {
        new Chart(nivelCtx, {
            type: 'doughnut',
            data: {
                labels: Object.keys(mediasNivel),
                datasets: [{
                    label: 'Puntaje Promedio por Nivel',
                    data: Object.values(mediasNivel),
                    backgroundColor: [
                        'rgba(255, 206, 86, 0.7)',
                        'rgba(75, 192, 192, 0.7)',
                        'rgba(153, 102, 255, 0.7)'
                    ],
                    borderColor: [
                        'rgba(255, 206, 86, 1)',
                        'rgba(75, 192, 192, 1)',
                        'rgba(153, 102, 255, 1)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    },
                    title: {
                        display: true,
                        text: 'Distribución por Nivel Socioeconómico'
                    }
                }
            }
        });
    }
});

// Función para confirmar eliminación
function confirmarEliminacion(id) {
    if (confirm('¿Está seguro de que desea eliminar esta evaluación?')) {
        document.getElementById('form-eliminar-' + id).submit();
    }
}
