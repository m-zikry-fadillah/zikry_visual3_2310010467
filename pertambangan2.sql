-- phpMyAdmin SQL Dump
-- version 5.0.2
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 11 Nov 2025 pada 11.27
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 7.4.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `pertambangan2`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `checklistunit`
--

CREATE TABLE `checklistunit` (
  `Id` int(11) NOT NULL,
  `ListUnit` varchar(100) NOT NULL,
  `operator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Struktur dari tabel `hauling`
--

CREATE TABLE `hauling` (
  `id` int(11) NOT NULL,
  `Loading` varchar(100) DEFAULT NULL,
  `Dumping` varchar(100) DEFAULT NULL,
  `LokasiLoading` varchar(100) DEFAULT NULL,
  `LokasiHauling` varchar(100) DEFAULT NULL,
  `Waktu` datetime DEFAULT NULL,
  `operator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Struktur dari tabel `operator`
--

CREATE TABLE `operator` (
  `ID` int(11) NOT NULL,
  `nama` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `operator`
--

INSERT INTO `operator` (`ID`, `nama`) VALUES
(2, 'Zikry'),
(3, 'Truk');

-- --------------------------------------------------------

--
-- Struktur dari tabel `troubleunit`
--

CREATE TABLE `troubleunit` (
  `id` int(11) NOT NULL,
  `keteranganUnit` text DEFAULT NULL,
  `operator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `checklistunit`
--
ALTER TABLE `checklistunit`
  ADD PRIMARY KEY (`Id`),
  ADD KEY `operator_id` (`operator_id`);

--
-- Indeks untuk tabel `hauling`
--
ALTER TABLE `hauling`
  ADD PRIMARY KEY (`id`),
  ADD KEY `operator_id` (`operator_id`);

--
-- Indeks untuk tabel `operator`
--
ALTER TABLE `operator`
  ADD PRIMARY KEY (`ID`);

--
-- Indeks untuk tabel `troubleunit`
--
ALTER TABLE `troubleunit`
  ADD PRIMARY KEY (`id`),
  ADD KEY `operator_id` (`operator_id`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `checklistunit`
--
ALTER TABLE `checklistunit`
  MODIFY `Id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT untuk tabel `hauling`
--
ALTER TABLE `hauling`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT untuk tabel `operator`
--
ALTER TABLE `operator`
  MODIFY `ID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT untuk tabel `troubleunit`
--
ALTER TABLE `troubleunit`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `checklistunit`
--
ALTER TABLE `checklistunit`
  ADD CONSTRAINT `checklistunit_ibfk_1` FOREIGN KEY (`operator_id`) REFERENCES `operator` (`ID`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Ketidakleluasaan untuk tabel `hauling`
--
ALTER TABLE `hauling`
  ADD CONSTRAINT `hauling_ibfk_1` FOREIGN KEY (`operator_id`) REFERENCES `operator` (`ID`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Ketidakleluasaan untuk tabel `troubleunit`
--
ALTER TABLE `troubleunit`
  ADD CONSTRAINT `troubleunit_ibfk_1` FOREIGN KEY (`operator_id`) REFERENCES `operator` (`ID`) ON DELETE SET NULL ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
