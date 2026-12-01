async function showLinesSite(container) {
    container.replaceChildren();
    const lines = await getLines();
    if (lines.length === 0) {
        const p = document.createElement("p");
        p.innerText = "no lines";
        container.appendChild(p);
        return;
    }

    for (const i in lines) {
        const lineName = document.createElement("h2");
        const a = document.createElement("a");
        lineName.innerText = "Line " + lines[i].name;
        a.appendChild(lineName);
        const infoList = ["color", "type", "id"];
        for (const info in infoList) {
            const p = document.createElement("p");
            p.innerText = infoList[info] + ": " + lines[i][infoList[info]];
            a.appendChild(p);
        }
        a.style.cursor = "pointer";
        
        a.addEventListener("click", async () => {
            const url = new URL(window.location.href);
            url.searchParams.set("id", lines[i].id);
            history.pushState({}, "", url);
            window.location.reload();
        });

        container.appendChild(a);
    }
}

async function showLineSite(container, id) {
    container.replaceChildren();
    const line = await getLine(id);
    console.log(line);
    if (line == null) {
        const text = document.createElement("p");
        text.innerText = "line not found";
        container.appendChild(text);
        return;
    }
    const lineInfo = document.createElement("div");
    const lineName = document.createElement("h2");
    lineName.innerText = "Line " + line.name;
    lineInfo.appendChild(lineName);
    const infoList = ["color", "type", "id"];
    for (const info in infoList) {
        const p = document.createElement("p");
        p.innerText = infoList[info] + ": " + line[infoList[info]];
        lineInfo.appendChild(p);
    }
    container.appendChild(lineInfo);

    const stopsList = document.createElement("div");
    stopsList.style.display = "grid";
    stopsList.style.gridTemplateColumns = "repeat(3, minmax(0, 1fr))";
    stopsList.style.gap = "10px";
    renderStopImages(stopsList, await getStopsByLine(line.name));
    container.appendChild(stopsList);
}

async function getStopsByLine(lineName) {
    const stops = await getStops();
    let choosenStops = [];
    for (const stop in stops) {
        if (stops[stop].lines.includes(lineName)) {
            choosenStops.push(stops[stop]);
        }
    }
    return choosenStops;
}

const lineViewSite = document.getElementById("line-site-view");
const linesListView = document.getElementById("lines-list-view");
const linesContainer = document.getElementById("line-list");

const params = new URLSearchParams(window.location.search);const lineId = Number(params.get("id"));
if (lineId) {
    lineViewSite.hidden = false;
    linesListView.hidden = true;
    showLineSite(lineViewSite, lineId);
}
else {
    lineViewSite.hidden = true;
    linesListView.hidden = false;
    showLinesSite(linesContainer);
}
