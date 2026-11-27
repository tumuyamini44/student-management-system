function searchStudents() {
    const searchValue = document
        .getElementById("searchInput")
        .value.toLowerCase()
        .trim();

    const rows = document.querySelectorAll("#studentTable tbody tr");

    rows.forEach(function(row) {
        const studentDetails = row.innerText.toLowerCase();

        row.style.display = studentDetails.includes(searchValue)
            ? ""
            : "none";
    });
}