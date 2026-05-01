-- phpMyAdmin SQL Dump
-- version 4.0.4
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Feb 05, 2026 at 11:19 AM
-- Server version: 5.6.12-log
-- PHP Version: 5.4.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `stock_ml`
--
CREATE DATABASE IF NOT EXISTS `stock_ml` DEFAULT CHARACTER SET latin1 COLLATE latin1_swedish_ci;
USE `stock_ml`;

-- --------------------------------------------------------

--
-- Table structure for table `predictions`
--

CREATE TABLE IF NOT EXISTS `predictions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user` varchar(100) DEFAULT NULL,
  `algorithm` varchar(50) DEFAULT NULL,
  `prediction` varchar(50) DEFAULT NULL,
  `accuracy` float DEFAULT NULL,
  `date` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=27 ;

--
-- Dumping data for table `predictions`
--

INSERT INTO `predictions` (`id`, `user`, `algorithm`, `prediction`, `accuracy`, `date`) VALUES
(1, 'amsasi78@gmail.com', 'Fusion', '15561.796741275424', 0, '2026-02-05 07:44:46'),
(2, 'amsasi78@gmail.com', 'Fusion', '15561.01534804626', 0, '2026-02-05 07:45:00'),
(3, 'amsasi78@gmail.com', 'Fusion', '15568.78', -11.44, '2026-02-05 07:48:41'),
(4, 'amsasi78@gmail.com', 'Fusion', '15659.79', -11.53, '2026-02-05 07:53:39'),
(5, 'amsasi78@gmail.com', 'Fusion', '15516.53', -11.38, '2026-02-05 07:53:52'),
(6, 'amsasi78@gmail.com', 'Fusion', '15568.61', -11.44, '2026-02-05 07:54:55'),
(7, 'amsasi78@gmail.com', 'Fusion', '15630.89', -33.89, '2026-02-05 07:58:52'),
(8, 'amsasi78@gmail.com', 'Fusion', '15529.01', -34.32, '2026-02-05 07:59:04'),
(9, 'amsasi78@gmail.com', 'Fusion', '15476.81', -34.54, '2026-02-05 07:59:12'),
(10, 'amsasi78@gmail.com', 'Fusion', '15650.94', -33.81, '2026-02-05 08:00:01'),
(11, 'amsasi78@gmail.com', 'Fusion', '15559.45', -34.2, '2026-02-05 08:00:14'),
(12, 'amsasi78@gmail.com', 'Fusion', '19598.51', -17.11, '2026-02-05 08:05:19'),
(13, 'amsasi78@gmail.com', 'Fusion', '19712.49', -16.63, '2026-02-05 08:05:27'),
(14, 'amsasi78@gmail.com', 'Fusion', '19594.55', -17.13, '2026-02-05 08:05:35'),
(15, 'amsasi78@gmail.com', 'Fusion', '19711.22', 0, '2026-02-05 08:14:00'),
(16, 'amsasi78@gmail.com', 'Fusion', '19603.9', 0, '2026-02-05 08:15:30'),
(17, 'amsasi78@gmail.com', 'Fusion', '19610.42', 0, '2026-02-05 08:15:39'),
(18, 'amsasi78@gmail.com', 'Fusion', '19713.44', 0, '2026-02-05 08:15:48'),
(19, 'amsasi78@gmail.com', 'Fusion', '19609.05', 0, '2026-02-05 08:16:04'),
(20, 'amsasi78@gmail.com', 'Fusion', '19575.44', 0, '2026-02-05 08:19:26'),
(21, 'amsasi78@gmail.com', 'RF+DT Fusion', '23683.67', 0, '2026-02-05 08:26:15'),
(22, 'amsasi78@gmail.com', 'RF+DT Fusion', '23699.25', 0, '2026-02-05 08:26:48'),
(23, 'amsasi78@gmail.com', 'RF+DT Fusion', '23741.98', 0, '2026-02-05 08:26:56'),
(24, 'amsasi78@gmail.com', 'RF+DT Fusion', '23743.53', 0, '2026-02-05 08:27:27'),
(25, 'amsasi78@gmail.com', 'RF+DT Fusion', '23682.28', 0, '2026-02-05 08:27:35'),
(26, 'prem@gmail.com', 'RF+DT Fusion', '23653.59', 0, '2026-02-05 11:16:12');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE IF NOT EXISTS `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  `role` varchar(20) DEFAULT 'user',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=6 ;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `password`, `role`) VALUES
(2, 'Admin', 'admin@gmail.com', 'admin123', 'admin'),
(3, 'SasiKumar.A.M', 'amsasi78@gmail.com', 'amsasi123', 'user'),
(4, 'HariniSasi', 'harinisasi@gmail.com', 'sasiRani$123', 'user'),
(5, 'PremKumar.M', 'prem@gmail.com', 'Prem$123', 'user');

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
