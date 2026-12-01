const stopDetails = document.getElementById("stop-details");
const list = document.getElementById("stop-list");
const searchInput = document.getElementById("stop-search");
const stopsListView = document.getElementById("stops-list-view");

async function initializeStops() {
    const stops = await getStops();
    renderStopImages(list, stops);
    searchInput.addEventListener("input", () => {
        renderStopImages(list, stops, searchInput.value);
    });
}

const params = new URLSearchParams(window.location.search);const stopId = Number(params.get("id"));
if (stopId) {
    stopsListView.hidden = true;
    renderStop(stopId, stopDetails);
}
else {
    stopsListView.hidden = false;
    initializeStops();
}
