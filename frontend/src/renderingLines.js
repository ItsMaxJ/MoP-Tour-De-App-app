function allLinesSite(container, lines, query = "") {
    const searchTerms = query
        .split(",")
        .map(term => term.trim().toLocaleLowerCase())
        .filter(Boolean);

    const matchingLines = lines.filter(line =>
        searchTerms.length === 0 ||
        searchTerms.some(term =>
            line.name.toLocaleLowerCase().includes(term)
        )
    );

	container.replaceChildren();
	if (matchingLines.length === 0) {
		container.textContent = "No lines found";
		return;
	}

    for (const i in matchingLines) {
        const a = document.createElement("a");
        a.classList.add("mouse-hover");

        const lineInfoList = ["number", "type"];
        lineInfo(a, lineInfoList, matchingLines[i]);
        
        a.addEventListener("click", async () => {
            const url = new URL(window.location.href);
            url.searchParams.set("line", matchingLines[i].id);
            window.location.href = url;
        });

        container.appendChild(a);
    }
}

function lineInfo(container, infoList, line) {
    const lineInfoDiv = document.createElement("div");
    lineInfoDiv.style.marginBottom = "10px";
    const lineName = document.createElement("h1");
    lineName.innerText = "Line " + line.name;
    lineName.style.textAlign = "center";
    lineInfoDiv.appendChild(lineName);
    for (const info in infoList) {
        const p = document.createElement("p");
        p.innerText = infoList[info] + ": " + line[infoList[info]];
        p.style.textAlign = "center";
        lineInfoDiv.appendChild(p);
    }
    container.appendChild(lineInfoDiv);
}

async function singleLineSite(container, line) {
    container.replaceChildren();
    if (line === null) {
        container.textContent = "line not found";
        return;
    }
    
    const lineInfoList = ["number", "type", "id"];
    lineInfo(container, lineInfoList, line);
    
    const p = document.createElement("p");
    p.innerText = "Directions:";
    p.style.textAlign = "center";
    p.style.margin = "0px";
    p.style.marginTop = "20px";
    container.appendChild(p);
    
    const dirsDiv = document.createElement("div");
    container.appendChild(dirsDiv);
    lineRoutes(dirsDiv, line);
}

async function getStopsByIds(ids) {
    return Promise.all(ids.map(id => getStop(id)));
}

function lineRoutes(container, line) {
    container.replaceChildren();
    if (!line.routes || line.routes.length === 0) {
        container.textContent = "no routes";
        return;
    }

    container.classList.add("line-dir-div");
    container.style.gridTemplateColumns = `repeat(${line.routes.length}, 1fr)`;

    for (let i = 0; i < line.routes.length; i++) {
        const route = line.routes[i];
        const journey = line.journeys[i];
        
        const a = document.createElement("a");
        a.classList.add("mouse-hover", "direction-btn");
        a.style.display = "block";
        a.style.textAlign = "center";
        
        a.addEventListener("click", () => {
            const url = new URL(window.location.href);
            url.searchParams.set("route", route.id);
            window.location.href = url;
        });
        
        const badge = document.createElement("span");
        badge.className = "direction-badge";
        badge.textContent = journey.direction.toUpperCase();
        badge.style.background = line.color;
        badge.style.color = "white";
        badge.style.padding = "2px 8px";
        badge.style.borderRadius = "4px";
        badge.style.fontSize = "12px";
        badge.style.marginBottom = "4px";
        badge.style.display = "inline-block";
        
        const text = document.createElement("p");
        text.style.margin = "0";
        text.style.whiteSpace = "nowrap";
        text.innerText = route.name;
        
        const count = document.createElement("span");
        count.className = "stops-count";
        count.textContent = `${route.stops.length} stops`;
        count.style.fontSize = "12px";
        count.style.color = "#666";
        count.style.display = "block";
        count.style.marginTop = "4px";

        a.appendChild(badge);
        a.appendChild(text);
        a.appendChild(count);
        container.appendChild(a);
    }
}

async function lineRouteSite(container, line, routeId) {
    container.replaceChildren();
    
    if (!line) {
        container.innerText = "line not found";
        return;
    }
    
    const route = line.routes.find((r) => r.id === Number(routeId));
    if (!route) {
        container.innerText = "line route not found";
        return;
    }
    
    const header = document.createElement("div");
    header.style.marginBottom = "15px";
    header.style.padding = "10px";
    header.style.background = line.color;
    header.style.color = "white";
    header.style.borderRadius = "4px";
    header.innerHTML = `
        <h2 style="margin:0;">Line ${line.name}</h2>
        <p style="margin:5px 0;">Number: ${line.number} • Type: ${line.type}</p>
        <p style="margin:0; font-size:14px; opacity:0.9;">Direction: ${route.name}</p>
    `;

    const backBtn = document.createElement("button");
    backBtn.textContent = "← Back to Line";
    backBtn.style.padding = "6px 12px";
    backBtn.style.background = "rgba(255,255,255,0.2)";
    backBtn.style.border = "1px solid rgba(255,255,255,0.3)";
    backBtn.style.color = "white";
    backBtn.style.borderRadius = "4px";
    backBtn.style.cursor = "pointer";
    backBtn.style.fontSize = "14px";
    backBtn.addEventListener("click", () => {
        const url = new URL(window.location.href);
        url.searchParams.delete("route");
        window.location.href = url;
    });
    
    header.appendChild(backBtn);
    container.appendChild(header);
    
    const ids = route.stops.map(s => s.id);
    const stopsContainer = document.createElement("div");
    stopsContainer.classList.add("stop-list");
    container.appendChild(stopsContainer);
    renderStopImages(stopsContainer, await getStopsByIds(ids));
}
