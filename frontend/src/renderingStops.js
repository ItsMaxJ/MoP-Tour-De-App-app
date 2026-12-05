function renderStopImages(container, stops, query = "") {
	const normalizedQuery = query.trim().toLocaleLowerCase();
	const matchingStops = stops.filter(stop =>
		stop.name.toLocaleLowerCase().includes(normalizedQuery)
	);

	container.replaceChildren();
	if (matchingStops.length === 0) {
		container.textContent = normalizedQuery ? "No stops found" : "No stops";
		return;
	}
	for (const stop of matchingStops) {
		const stopDiv = document.createElement("div");
		const a = document.createElement("a");
		a.classList.add("mouse-hover");
		const img = document.createElement("img");
		img.src = stop.image_url;
		img.alt = "stop image";
		img.style.display = "block";
		img.style.width = "100%";
		a.appendChild(img);
		const name = document.createElement("p");
		name.innerText = stop.name;
		name.classList.add("stop-name-text");
		a.appendChild(name);
		a.style.cursor = "pointer";
		a.addEventListener("click", async () => {
			const url = new URL("/stops", window.location.origin);
			url.searchParams.set("id", stop.id);
			window.location.href = url;
		});
		stopDiv.appendChild(a);

		const lineLink = document.createElement("a");
		lineLink.classList.add("mouse-hover");
		const p = document.createElement("p");p.innerText = "→ " + stop.lines;
		lineLink.appendChild(p);
		lineLink.style.cursor = "pointer";
		lineLink.addEventListener("click", async () => {
			const url = new URL("/lines", window.location.origin);
			url.searchParams.set("search", stop.lines);
			window.location.href = url;
		});
		lineLink.classList.add("stop-lines-box");
		stopDiv.appendChild(lineLink);

		container.appendChild(stopDiv);
	}
}

async function renderStop(id, container) {
	const stop = await getStop(id);
	container.replaceChildren();
	if (stop == null) {
		container.textContent = "stop not found";
		return;
	}
	container.style.display = "flex";container.style.gap = "5px";container.style.alignItems = "flex-start";
	const img = document.createElement("img");
	img.src = stop.image_url;
	img.style.width = "50%";
	img.style.objectFit = "cover";
	container.appendChild(img);
	const textContainer = document.createElement("div");
	textContainer.style.flex = "1";
	for (const [key, value] of Object.entries(stop)) {
		const p = document.createElement("p");
		p.innerText = `${key}: ${value}`;
		textContainer.appendChild(p);
	}
	container.appendChild(textContainer);
}
