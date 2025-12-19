-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Mar 16, 2024 at 09:54 AM
-- Server version: 8.2.0
-- PHP Version: 8.2.13

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `lab_pedagogy`
--

-- --------------------------------------------------------

--
-- Table structure for table `course`
--

DROP TABLE IF EXISTS `course`;
CREATE TABLE IF NOT EXISTS `course` (
  `course_code` varchar(10) NOT NULL,
  `course_name` text NOT NULL,
  PRIMARY KEY (`course_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `course`
--

INSERT INTO `course` (`course_code`, `course_name`) VALUES
('00', 'mm'),
('098', 'asd'),
('123', 'qwe'),
('1234', 'abc'),
('1234556', 'n'),
('21CSL35', 'java programming'),
('21CSL381', 'mastering office'),
('21CSL46', 'python programming'),
('21CSL481', 'web programming'),
('32', 'mm');

-- --------------------------------------------------------

--
-- Table structure for table `experiments`
--

DROP TABLE IF EXISTS `experiments`;
CREATE TABLE IF NOT EXISTS `experiments` (
  `experiment_number` int NOT NULL,
  `experiment_title` text NOT NULL,
  PRIMARY KEY (`experiment_number`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `experiments`
--

INSERT INTO `experiments` (`experiment_number`, `experiment_title`) VALUES
(1, 'creating profile b'),
(2, 'creating college website'),
(3, 'multiplication table'),
(4, 'adding two number'),
(5, 'simple calculator'),
(6, 'average of two marks'),
(7, 'fetch weather data'),
(8, 'microsoft word'),
(9, 'powerpoint presentation');

-- --------------------------------------------------------

--
-- Table structure for table `includes`
--

DROP TABLE IF EXISTS `includes`;
CREATE TABLE IF NOT EXISTS `includes` (
  `experiment_number` int NOT NULL,
  `course_code` varchar(10) NOT NULL,
  PRIMARY KEY (`experiment_number`,`course_code`),
  KEY `course_code` (`course_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `includes`
--

INSERT INTO `includes` (`experiment_number`, `course_code`) VALUES
(1, '123'),
(8, '21CSL381'),
(9, '21CSL381'),
(1, '21CSL46'),
(6, '21CSL46'),
(7, '21CSL46'),
(1, '21CSL481'),
(2, '21CSL481'),
(3, '21CSL481'),
(1, '32');

-- --------------------------------------------------------

--
-- Table structure for table `instructor`
--

DROP TABLE IF EXISTS `instructor`;
CREATE TABLE IF NOT EXISTS `instructor` (
  `instructor_id` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `phone_number` double NOT NULL,
  `email_id` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `department` text NOT NULL,
  `specialization` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`instructor_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `instructor`
--

INSERT INTO `instructor` (`instructor_id`, `name`, `phone_number`, `email_id`, `department`, `specialization`, `password`) VALUES
('0', 'm', 1234567890, 'm@gmail.com', 'AIML', 'AI', '6f8f57715090da2632453988d9a1501b');

-- --------------------------------------------------------

--
-- Table structure for table `lab_session`
--

DROP TABLE IF EXISTS `lab_session`;
CREATE TABLE IF NOT EXISTS `lab_session` (
  `lsid` int NOT NULL,
  `day` text NOT NULL,
  `time` text NOT NULL,
  `location` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `course_code` varchar(10) NOT NULL,
  PRIMARY KEY (`lsid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `lab_session`
--

INSERT INTO `lab_session` (`lsid`, `day`, `time`, `location`, `course_code`) VALUES
(4, 'friday', '08:30:00', 'ML', ''),
(7, 'saturday', '04:30', 'EC', '01'),
(100, 'saturday', '10:30', 'ai', '00');

-- --------------------------------------------------------

--
-- Table structure for table `student`
--

DROP TABLE IF EXISTS `student`;
CREATE TABLE IF NOT EXISTS `student` (
  `name` text NOT NULL,
  `student_id` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `phone_number` double NOT NULL,
  `email_id` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `department` text NOT NULL,
  `password` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `student`
--

INSERT INTO `student` (`name`, `student_id`, `phone_number`, `email_id`, `department`, `password`) VALUES
('m', '0', 1234567890, 'm@gmail.com', 'm', '6f8f57715090da2632453988d9a1501b'),
('xyz', '4JN21AI000', 9784563210, 'xyz@gmail.com', 'AIML', 'd16fb36f'),
('arya', '4JN21AI001', 9852301476, 'arya@jnnce.ac.in', 'AIML', ''),
('aisha', '4JN21AI002', 81975269755, 'aisha274@gmail.com', 'CSE', ''),
('rohan', '4JN21AI003', 8197523648, 'rohan123@jnnce.ac.in', 'CSE', ''),
('priya', '4JN21AI004', 9988155442, 'priya234@gmail.com', 'AIML', ''),
('diya', '4JN21AI005', 9955223366, 'diya@jnnce.ac.in', 'AIML', ''),
('Shanavi . V', '4JN21AI045', 6987456321, 'abc@gmail.com', 'Aiml', '67497e51'),
('abc', '4JN21AI111', 6987456321, 'abc@gmail.com', 'AIML', '1f86cb9e04a5a6062d96bbe7fada80fe'),
('vvnbb', '65', 122222, 'xyz@gmail.com', 'AIML', '6f8f57715090da2632453988d9a1501b');

-- --------------------------------------------------------

--
-- Table structure for table `supervises`
--

DROP TABLE IF EXISTS `supervises`;
CREATE TABLE IF NOT EXISTS `supervises` (
  `instructor_id` varchar(10) NOT NULL,
  `lsid` int NOT NULL,
  PRIMARY KEY (`instructor_id`,`lsid`),
  KEY `sid` (`lsid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `supervises`
--

INSERT INTO `supervises` (`instructor_id`, `lsid`) VALUES
('0', 4);

-- --------------------------------------------------------

--
-- Table structure for table `takes`
--

DROP TABLE IF EXISTS `takes`;
CREATE TABLE IF NOT EXISTS `takes` (
  `student_id` varchar(10) NOT NULL,
  `course_code` varchar(10) NOT NULL,
  PRIMARY KEY (`student_id`,`course_code`),
  KEY `course_code` (`course_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `takes`
--

INSERT INTO `takes` (`student_id`, `course_code`) VALUES
('0', '00'),
('4JN21AI000', '00'),
('4JN21AI045', '00'),
('0', '1234'),
('4JN21AI000', '1234'),
('4JN21AI045', '1234'),
('4JN21AI004', '21CSL35'),
('4JN21AI000', '21CSL381'),
('4JN21AI002', '21CSL381'),
('4JN21AI001', '21CSL46'),
('4JN21AI003', '21CSL46'),
('4JN21AI005', '21CSL481');

-- --------------------------------------------------------

--
-- Table structure for table `teaches`
--

DROP TABLE IF EXISTS `teaches`;
CREATE TABLE IF NOT EXISTS `teaches` (
  `instructor_id` varchar(10) NOT NULL,
  `course_code` varchar(10) NOT NULL,
  PRIMARY KEY (`instructor_id`,`course_code`),
  KEY `teaches_ibfk_3` (`course_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `teaches`
--

INSERT INTO `teaches` (`instructor_id`, `course_code`) VALUES
('0', '21CSL35');

--
-- Constraints for dumped tables
--

--
-- Constraints for table `includes`
--
ALTER TABLE `includes`
  ADD CONSTRAINT `includes_ibfk_1` FOREIGN KEY (`course_code`) REFERENCES `course` (`course_code`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `includes_ibfk_2` FOREIGN KEY (`experiment_number`) REFERENCES `experiments` (`experiment_number`) ON DELETE RESTRICT ON UPDATE RESTRICT;

--
-- Constraints for table `supervises`
--
ALTER TABLE `supervises`
  ADD CONSTRAINT `supervises_ibfk_1` FOREIGN KEY (`instructor_id`) REFERENCES `instructor` (`instructor_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `supervises_ibfk_2` FOREIGN KEY (`lsid`) REFERENCES `lab_session` (`lsid`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `takes`
--
ALTER TABLE `takes`
  ADD CONSTRAINT `takes_ibfk_1` FOREIGN KEY (`student_id`) REFERENCES `student` (`student_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  ADD CONSTRAINT `takes_ibfk_2` FOREIGN KEY (`course_code`) REFERENCES `course` (`course_code`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `teaches`
--
ALTER TABLE `teaches`
  ADD CONSTRAINT `teaches_ibfk_2` FOREIGN KEY (`instructor_id`) REFERENCES `instructor` (`instructor_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `teaches_ibfk_3` FOREIGN KEY (`course_code`) REFERENCES `course` (`course_code`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
