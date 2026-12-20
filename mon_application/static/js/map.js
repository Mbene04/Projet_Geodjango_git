////////////////////////////////////////////////////
// LÉGENDE DE LA CARTE

////////////////////////////////////////////////////
// LÉGENDE DE LA CARTE

const legend = L.control({ position: 'bottomright' });

legend.onAdd = function (map) {

    const div = L.DomUtil.create('div', 'info legend');

    const couleurs = {
        "Hôpital public / privé": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico-social": "#9E9E9E"
    };

    div.innerHTML = `
        <h4>Établissements sanitaires</h4>
    `;

    for (const categorie in couleurs) {

        div.innerHTML += `
            <div class="legend-item">
                <span class="legend-cercle"
                    style="background-color: ${couleurs[categorie]}">
                </span>
                ${categorie}
            </div>
        `;
    }

    return div;
};

////////////////////////////////////////////////////
// Helper functions
const getColorByType = (type) => {
    const colors = {
        'Hôpital privé': '#e92525',
        'Hôpital public': '#e92525',
        'Centre de santé': '#247bcc',
        'Poste de santé': '#1cdd46',
        'Centre médico-social': '#9E9E9E'
    };
    return colors[type] || '#2b4d63';
};

const styleFunction = (feature) => {
    return {
        fillColor: getColorByType(feature.properties.categorie),
        weight: 2,
        opacity: 1,
        color: 'black',
        dashArray: '3',
        fillOpacity: 0.9
    };
};

//const etablissements = JSON.parse(document.getElementById('etablissements').textContent);

window.addEventListener('map:init', function(e) {

    const map = e.detail.map;
   const lc = L.control.layers().addTo(map);

    // 1. Affichage des établissements sanitaires
    fetch("/geojson_etalissement/")
    .then(response => {
        if (!response.ok) throw new Error("Erreur HTTP établissements");
        return response.json();
    })
    .then(data => {

        const etaBlissement = L.geoJSON(data, {
            pointToLayer(feature, latlng) {
                return L.circleMarker(latlng, styleFunction(feature));
            },

            onEachFeature: function(feature, layer) {
                const nom = feature.properties.nom;
                layer.bindPopup(`<b>${nom}</b>`);
            }
        });

        etaBlissement.addTo(map);
        lc.addOverlay(etaBlissement, 'Établissements');

        map.fitBounds(etaBlissement.getBounds());

       if (!map.hasLayer(legend)) {
    legend.addTo(map);
}
    });


    // 2. Affichage des communes
    fetch("/communes/")
    .then(response => {
        if (!response.ok) throw new Error("Erreur HTTP communes");
        return response.json();
    })
    .then(data => {

        const communesLayer = L.geoJSON(data, {

            style: {
                color: "blue",
                weight: 2,
                fillColor: "lightblue",
                fillOpacity: 0.1
            },

            onEachFeature: function(feature, layer) {
                const nom = feature.properties.nom;
                layer.bindPopup(`<b>Commune : ${nom}</b>`);
            }
        });

        communesLayer.addTo(map);
        lc.addOverlay(communesLayer, 'Communes');

    })
    .catch(error => console.error("Erreur communes :", error));

}, false);