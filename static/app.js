// FDI Predictor - Frontend JavaScript

// Initialize range value displays and Select2
document.addEventListener('DOMContentLoaded', function() {
    // Initialize Select2 for searchable dropdown
    $('#country').select2({
        placeholder: "🔍 Search or select a country...",
        allowClear: true,
        width: '100%'
    });

    // Set up range input listeners
    const rangeInputs = document.querySelectorAll('input[type="range"]');
    rangeInputs.forEach(input => {
        const valueDisplay = document.getElementById(`value_${input.id}`);
        
        // Update display when range changes
        input.addEventListener('input', function() {
            valueDisplay.textContent = parseFloat(this.value).toFixed(1);
        });
    });

    // Country selection handler
    $('#country').on('change', function() {
        loadCountryData();
    });

    // Form submission handler
    const form = document.getElementById('predictionForm');
    form.addEventListener('submit', handleSubmit);
});

// Increment value by 0.5
function incrementValue(inputId) {
    const input = document.getElementById(inputId);
    const currentValue = parseFloat(input.value);
    const newValue = Math.min(100, currentValue + 0.5);
    input.value = newValue;
    
    const display = document.getElementById(`value_${inputId}`);
    display.textContent = newValue.toFixed(1);
}

// Decrement value by 0.5
function decrementValue(inputId) {
    const input = document.getElementById(inputId);
    const currentValue = parseFloat(input.value);
    const newValue = Math.max(0, currentValue - 0.5);
    input.value = newValue;
    
    const display = document.getElementById(`value_${inputId}`);
    display.textContent = newValue.toFixed(1);
}

// Load country data when selected
async function loadCountryData() {
    const countryName = document.getElementById('country').value;
    
    if (!countryName) {
        return;
    }

    try {
        const response = await fetch(`/api/country/${encodeURIComponent(countryName)}`);
        
        if (!response.ok) {
            throw new Error('Country data not found');
        }

        const data = await response.json();
        const features = data.features;

        // Map feature names to input IDs
        const featureMapping = {
            'Access to finance': 'access_to_finance',
            'Access to land': 'access_to_land',
            'Business licenses and permits': 'business_licenses',
            'Corruption': 'corruption',
            'Courts': 'courts',
            'Crime, theft and disorder': 'crime',
            'Customs and trade regulations': 'customs',
            'Electricity': 'electricity',
            'Inadequately educated workforce': 'educated_workforce',
            'Labor regulations': 'labor_regulations',
            'Political instability': 'political_instability',
            'Practices of the informal sector': 'informal_sector',
            'Tax administration': 'tax_administration',
            'Tax rates': 'tax_rates',
            'Transportation': 'transportation'
        };

        // Update all input values
        for (const [featureName, inputId] of Object.entries(featureMapping)) {
            const value = features[featureName];
            const input = document.getElementById(inputId);
            const display = document.getElementById(`value_${inputId}`);
            
            if (input && value !== undefined) {
                input.value = value;
                display.textContent = parseFloat(value).toFixed(1);
            }
        }

    } catch (error) {
        console.error('Error loading country data:', error);
        alert('Error loading country data. Please try again.');
    }
}

// Handle form submission
async function handleSubmit(event) {
    event.preventDefault();

    // Show loading, hide results
    document.getElementById('loading').classList.add('show');
    document.getElementById('results').classList.remove('show');

    // Collect form data
    const formData = {
        access_to_finance: parseFloat(document.getElementById('access_to_finance').value),
        access_to_land: parseFloat(document.getElementById('access_to_land').value),
        business_licenses: parseFloat(document.getElementById('business_licenses').value),
        corruption: parseFloat(document.getElementById('corruption').value),
        courts: parseFloat(document.getElementById('courts').value),
        crime: parseFloat(document.getElementById('crime').value),
        customs: parseFloat(document.getElementById('customs').value),
        electricity: parseFloat(document.getElementById('electricity').value),
        educated_workforce: parseFloat(document.getElementById('educated_workforce').value),
        labor_regulations: parseFloat(document.getElementById('labor_regulations').value),
        political_instability: parseFloat(document.getElementById('political_instability').value),
        informal_sector: parseFloat(document.getElementById('informal_sector').value),
        tax_administration: parseFloat(document.getElementById('tax_administration').value),
        tax_rates: parseFloat(document.getElementById('tax_rates').value),
        transportation: parseFloat(document.getElementById('transportation').value)
    };

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        if (!response.ok) {
            throw new Error('Prediction failed');
        }

        const result = await response.json();
        displayResults(result);

    } catch (error) {
        console.error('Error making prediction:', error);
        alert('Error making prediction. Please check your inputs and try again.');
    } finally {
        document.getElementById('loading').classList.remove('show');
    }
}

// Display prediction results
function displayResults(result) {
    // Update classification badge
    const classificationBadge = document.getElementById('classification-badge');
    classificationBadge.textContent = result.classification;
    classificationBadge.className = 'badge';
    
    if (result.classification === 'High FDI') {
        classificationBadge.classList.add('badge-high');
    } else {
        classificationBadge.classList.add('badge-low');
    }

    // Update risk badge
    const riskBadge = document.getElementById('risk-badge');
    riskBadge.textContent = result.risk_level;
    riskBadge.className = 'risk-badge';
    
    if (result.risk_level === 'Low Risk') {
        riskBadge.classList.add('risk-low');
    } else if (result.risk_level === 'Moderate Risk') {
        riskBadge.classList.add('risk-moderate');
    } else if (result.risk_level === 'High Risk') {
        riskBadge.classList.add('risk-high');
    } else {
        riskBadge.classList.add('risk-very-high');
    }

    // Update confidence bar
    const confidenceFill = document.getElementById('confidence-fill');
    confidenceFill.style.width = result.confidence + '%';
    confidenceFill.textContent = result.confidence.toFixed(1) + '% Confidence';

    // Update probability
    const probability = document.getElementById('probability');
    probability.textContent = (result.probability * 100).toFixed(1) + '%';

    // Update top obstacles
    const obstaclesList = document.getElementById('obstacles-list');
    obstaclesList.innerHTML = '';
    
    result.top_obstacles.forEach(obstacle => {
        const obstacleDiv = document.createElement('div');
        obstacleDiv.className = 'obstacle-item';
        obstacleDiv.innerHTML = `
            <div class="obstacle-name">${obstacle.name}</div>
            <div class="obstacle-value">${obstacle.value.toFixed(1)}</div>
        `;
        obstaclesList.appendChild(obstacleDiv);
    });

    // Update recommendations
    const recommendationsList = document.getElementById('recommendations-list');
    recommendationsList.innerHTML = '';
    
    result.recommendations.forEach(recommendation => {
        const li = document.createElement('li');
        li.textContent = recommendation;
        recommendationsList.appendChild(li);
    });

    // Show results
    document.getElementById('results').classList.add('show');
    
    // Scroll to results
    document.getElementById('results').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Reset form to default values
function resetForm() {
    // Reset country selector
    $('#country').val(null).trigger('change');

    // Reset all range inputs
    const rangeInputs = document.querySelectorAll('input[type="range"]');
    rangeInputs.forEach(input => {
        input.value = 0;
        const valueDisplay = document.getElementById(`value_${input.id}`);
        valueDisplay.textContent = '0.0';
    });

    // Hide results
    document.getElementById('results').classList.remove('show');
}

// Validate inputs (called before submission)
function validateInputs(formData) {
    for (const [key, value] of Object.entries(formData)) {
        if (value < 0 || value > 100) {
            alert(`Invalid value for ${key}. Please enter a value between 0 and 100.`);
            return false;
        }
    }
    return true;
}
