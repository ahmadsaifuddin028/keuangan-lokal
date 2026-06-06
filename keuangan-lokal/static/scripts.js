document.addEventListener("DOMContentLoaded", function () {
  // Fungsi untuk memformat angka ke Rupiah
  const formatRupiah = (number) => {
    return new Intl.NumberFormat("id-ID", {
      style: "currency",
      currency: "IDR",
      minimumFractionDigits: 0,
    }).format(number);
  };

  // Cari semua elemen dengan class format-rupiah
  const elements = document.querySelectorAll(".format-rupiah");

  elements.forEach((el) => {
    // Ambil nilai angka murni dari HTML
    const rawValue = parseInt(el.innerText, 10);

    // Format dan update text di dalam elemen
    if (!isNaN(rawValue)) {
      el.innerText = formatRupiah(rawValue);
    }
  });
});
