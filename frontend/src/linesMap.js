async function showLines(container, query) {
    const lines = await getLines();
    allLinesSite(container, lines, query === null ? "" : query);
    lineSearchInput.addEventListener("input", () => {
        allLinesSite(container, lines, lineSearchInput.value);
    });
}

const lineSearchInput = document.getElementById("line-search");
const lineViewSite = document.getElementById("line-site-view");
const linesListView = document.getElementById("lines-list-view");
const linesContainer = document.getElementById("line-list");

const params = new URLSearchParams(window.location.search);
const lineId = Number(params.get("line"));const routeId = params.get("route");
const searchText = params.get("search");params.delete("search");
const url = new URL(window.location.href);
url.search = params.toString();
window.history.replaceState({}, '', url);

(async () => {
    if (lineId) {
        lineViewSite.hidden = false;
        linesListView.hidden = true;
        if (routeId) {
            await lineRouteSite(lineViewSite, await getLine(lineId), routeId);
        }
        else {
            await singleLineSite(lineViewSite, await getLine(lineId));
        }
    }
    else {
        lineViewSite.hidden = true;
        linesListView.hidden = false;
        await showLines(linesContainer, searchText);
    }
})();
