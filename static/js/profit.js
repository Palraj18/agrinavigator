let chart;
let revision = 0;

function clearReport() {
  revision++;
  for (const id of ["summary", "analysis", "chartBox", "downloadBtn"]) {
    document.getElementById(id).classList.add("hidden");
  }
}

for (const id of ["crop", "area", "price"]) {
  document.getElementById(id).addEventListener("input", clearReport);
}

function calculateProfit() {
  clearReport();
  const current = revision;
  const cropDropdown = document.getElementById("crop");
  if (!cropDropdown.value || ![area.value, price.value].every(v => Number.isFinite(Number(v)) && Number(v) > 0)) {
    alert("Select a crop and enter positive numbers for area and market price.");
    return;
  }
  const selectedCropName = cropDropdown.options[cropDropdown.selectedIndex].text;

  fetch("/calculate-profit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      crop: cropDropdown.value,
      area: area.value,
      price: price.value
    })
  })
    .then(async res => {
      const data = await res.json();
      if (!res.ok) {
        if (current === revision) alert(data.error || "Could not calculate profit.");
        return null;
      }
      return data;
    })
    .then(d => {
      if (!d || current !== revision) return;
      // 1. SHOW SECTIONS
      summary.classList.remove("hidden");
      analysis.classList.remove("hidden");
      chartBox.classList.remove("hidden");
      downloadBtn.classList.remove("hidden");

      // 2. UPDATE CROP NAME IN HEADERS
      document.querySelectorAll(".selected-crop").forEach(span => {
        span.innerText = selectedCropName;
      });

      // 3. POPULATE SUMMARY BOXES
      revenue.innerText = "₹" + d.revenue.toLocaleString();
      cost.innerText = "₹" + d.totalCost.toLocaleString();
      profit.innerText = "₹" + d.profit.toLocaleString();
      roi.innerText = d.roi + "%";

      // 4. POPULATE ANALYSIS DETAILS
      costAcre.innerText = d.costPerAcre.toLocaleString();
      costKg.innerText = d.costPerKg.toLocaleString();
      areaOut.innerText = area.value;
      yield.innerText = d.totalYield.toLocaleString();
      sell.innerText = price.value;
      profitKg.innerText = d.profitPerKg.toLocaleString();
      margin.innerText = d.profitMargin;

      renderChart(d);
    })
    .catch(() => {
      if (current !== revision) return;
      clearReport();
      alert("Could not load the profit report. Please try again.");
    });
}

function renderChart(d) {
  if (chart) chart.destroy();

  chart = new Chart(profitChart, {
    type: "pie",
    data: {
      labels: ["Revenue", "Cost", "Profit"],
      datasets: [{
        data: [d.revenue, d.totalCost, d.profit],
        backgroundColor: ["#ff9800", "#00bcd4", "#e91e63"],
        borderWidth: 2,
        borderColor: "#ffffff"
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: true,
      animation: false, // Essential for PDF image capture
      plugins: {
        legend: {
          position: 'top',
          labels: { padding: 20, font: { size: 14, weight: 'bold' } }
        }
      }
    }
  });
}

// 5. DOWNLOAD REPORT LOGIC
document.getElementById("downloadBtn").addEventListener("click", () => {
  const { jsPDF } = window.jspdf;
  const doc = new jsPDF();

  const cropDropdown = document.getElementById("crop");
  const cropName = cropDropdown.options[cropDropdown.selectedIndex].text;
  
  // Clean text for PDF (Replace ₹ with Rs. to prevent encoding errors)
  const revText = revenue.innerText.replace("₹", "Rs. ");
  const costText = cost.innerText.replace("₹", "Rs. ");
  const profitText = profit.innerText.replace("₹", "Rs. ");

  // --- PDF HEADER ---
  doc.setFontSize(22);
  doc.setTextColor(46, 125, 50); // Green
  doc.text("Agricultural Profit Analysis Report", 20, 22);
  doc.setDrawColor(200, 200, 200);
  doc.line(20, 28, 190, 28);

  // --- DATA SECTION ---
  doc.setFontSize(14);
  doc.setTextColor(0, 0, 0);
  doc.setFont(undefined, 'bold');
  doc.text(`Crop: ${cropName}`, 20, 45);
  
  doc.setFont(undefined, 'normal');
  doc.text(`Land Size: ${area.value} Acres`, 20, 55);
  doc.text(`Market Price: Rs. ${price.value} / kg`, 20, 65);
  doc.text(`Total Yield: ${yield.innerText} kg`, 20, 75);

  // --- FINANCIALS ---
  doc.setFont(undefined, 'bold');
  doc.text(`Total Revenue: ${revText}`, 20, 95);
  doc.text(`Total Cost: ${costText}`, 20, 105);
  
  doc.setTextColor(233, 30, 99); // Pink for Profit
  doc.text(`Net Profit: ${profitText}`, 20, 115);
  
  doc.setTextColor(0, 188, 212); // Cyan for ROI
  doc.text(`ROI: ${roi.innerText}`, 20, 125);

  // --- PIE CHART ---
  const canvas = document.getElementById("profitChart");
  const chartImg = canvas.toDataURL("image/png", 1.0);
  // Center the image: (image, type, x, y, width, height)
  doc.addImage(chartImg, 'PNG', 45, 140, 120, 120);

  // --- FOOTER ---
  doc.setFontSize(10);
  doc.setTextColor(150, 150, 150);
  doc.text(`Generated on: ${new Date().toLocaleDateString()}`, 20, 285);

  doc.save(`${cropName}_Profit_Report.pdf`);
});
