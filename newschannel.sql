-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Nov 24, 2025 at 07:58 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `newschannel`
--

-- --------------------------------------------------------

--
-- Table structure for table `final_table`
--

CREATE TABLE `final_table` (
  `id` int(11) NOT NULL,
  `scrape_id` int(11) NOT NULL,
  `news_ids` varchar(11) DEFAULT NULL,
  `status` int(11) NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `final_table`
--

INSERT INTO `final_table` (`id`, `scrape_id`, `news_ids`, `status`) VALUES
(1, 1, NULL, 0),
(2, 2, NULL, 1);

-- --------------------------------------------------------

--
-- Table structure for table `latest_news`
--

CREATE TABLE `latest_news` (
  `id` int(11) NOT NULL,
  `scrape_id` int(11) NOT NULL,
  `newspaper_name` varchar(100) DEFAULT NULL,
  `title` varchar(500) DEFAULT NULL,
  `link` longtext DEFAULT NULL,
  `description` longtext DEFAULT NULL,
  `published_time` varchar(100) DEFAULT NULL,
  `saved_at` timestamp NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `latest_news`
--

INSERT INTO `latest_news` (`id`, `scrape_id`, `newspaper_name`, `title`, `link`, `description`, `published_time`, `saved_at`) VALUES
(1, 1, 'Dainik Amader Shomoy', 'ফুলকোর্ট সভা ডেকেছেন প্রধান বিচারপতি', 'https://www.dainikamadershomoy.com/details/019ab438ff82', 'ফুলকোর্ট সভা ডেকেছেন প্রধান বিচারপতি\n২৪ নভেম্বর ২০২৫, ১০:৫৭ এএম\nসুপ্রিম কোর্টের আপিল ও হাইকোর্ট বিভাগের সব বিচারপতিদের অংশগ্রহণে ফুলকোর্ট সভা ডেকেছেন প্রধান বিচারপতি ড. সৈয়দ রেফাত আহমেদ। আগামী ২৭ নভেম্বর বিকেল ৩টায় সুপ্রিম কোর্টের কনফারেন্স রুমে ফুলকোর্ট সভা অনুষ্ঠিত হবে।সোমবার (২৪ নভেম্বর) সুপ্রিম কোর্টের ডেপুটি রেজিস্ট্রার (প্রশাসন ও বিচার) মো. আতি...', '২৪ নভেম্বর ২০২৫, ১০:৫৭ এএম', '2025-11-24 05:08:33'),
(2, 1, 'Dainik Amader Shomoy', 'দিনের তাপমাত্রা অপরিবর্তিত থাকবে, জানাল অধিদপ্তর', 'https://www.dainikamadershomoy.com/details/019ab4326254', 'দিনের তাপমাত্রা অপরিবর্তিত থাকবে, জানাল অধিদপ্তর\n২৪ নভেম্বর ২০২৫, ১০:৪৯ এএম\nরাজধানী ঢাকা ও পার্শ্ববর্তী এলাকার আবহাওয়া আজ প্রধানত শুষ্ক থাকতে পারে বলে জানিয়েছে আবহাওয়া অধিদপ্তর। একই সঙ্গে দিনের তাপমাত্রা প্রায় অপরিবর্তিত থাকতে পারে বলেও জানানো হয়েছে। সোমবার (২৪ নভেম্বর) সকাল ৭টা থেকে পরবর্তী ৬ ঘণ্টার জন্য দেওয়া আবহাওয়ার পূর্বাভাসে এ তথ্য জানানো হয়েছে।...', '২৪ নভেম্বর ২০২৫, ১০:৪৯ এএম', '2025-11-24 05:08:33'),
(3, 1, 'Dainik Amader Shomoy', 'দেশে কত দামে আজ বিক্রি হচ্ছে স্বর্ণ', 'https://www.dainikamadershomoy.com/details/019ab430722f', 'দেশে কত দামে আজ বিক্রি হচ্ছে স্বর্ণ\n২৪ নভেম্বর ২০২৫, ১০:৪৭ এএম\nদেশের বাজারে গত বৃহস্পতিবার (২০ নভেম্বর) রাতে ভরিতে ১ হাজার ৩৫৩ টাকা কমিয়ে ২২ ক্যারেটের এক ভরি স্বর্ণের দাম ২ লাখ ৮ হাজার ১৬৭ টাকা নির্ধারণ করে বাংলাদেশ জুয়েলার্স এসোসিয়েশন (বাজুস)।আজ সোমবার (২৪ নভেম্বর) এ দামেই বিক্রি করা হবে।বিজ্ঞপ্তিতে বলা হয়, স্থানীয় বাজারে তেজাবি স্বর্ণের...', '২৪ নভেম্বর ২০২৫, ১০:৪৭ এএম', '2025-11-24 05:08:33'),
(4, 1, 'Dainik Amader Shomoy', 'ঢাকা ত্যাগ করেছেন ভুটানের প্রধানমন্ত্রী', 'https://www.dainikamadershomoy.com/details/019ab4132ff4', 'ঢাকা ত্যাগ করেছেন ভুটানের প্রধানমন্ত্রী\n২৪ নভেম্বর ২০২৫, ১০:১৫ এএম\nদুই দিনের রাষ্ট্রীয় সফর শেষে নিজ দেশে ফিরে গেলেন ভুটানের প্রধানমন্ত্রী শেরিং টোবগে। সোমবার (২৪ নভেম্বর) সকাল সাড়ে ৮টার দিকে হযরত শাহজালাল আন্তর্জাতিক বিমানবন্দর থেকে তাকে বহনকারী ফ্লাইটটি ভুটানের উদ্দেশ্যে ঢাকা ত্যাগ করে।বিমানবন্দরে তাকে বিদায় জানান পররাষ্ট্র উপদেষ্টা মো. তৌহিদ হোসেন। এ...', '২৪ নভেম্বর ২০২৫, ১০:১৫ এএম', '2025-11-24 05:08:33'),
(5, 1, 'Dainik Amader Shomoy', 'ইতিহাস গড়ে ফাইনালে মায়ামি', 'https://www.dainikamadershomoy.com/details/019ab3fd4d1d', 'ইতিহাস গড়ে ফাইনালে মায়ামি\n২৪ নভেম্বর ২০২৫, ০৯:৫১ এএম\nগোল করা কিংবা অ্যাসিস্টে দলের জয় নিশ্চিত করেই চলেছেন আর্জেন্টাইন মহাতারকা লিওনেল মেসি। তার পায়ের জাদুতে অবিশ্বাস্য গতিতে ছুটে চলেছে ইন্টার মায়ামি। ফুটবলের এই মহাতারকার দুর্দান্ত পারফরম্যান্সে মায়ামি প্রথমবারের মতো এমএলএস (মেজর লিগ সকার) প্লে-অফের ফাইনালে উঠে ইতিহাস গড়েছে।সোমবার (২৪ নভ...', '২৪ নভেম্বর ২০২৫, ০৯:৫১ এএম', '2025-11-24 05:08:33'),
(21, 1, 'Bhorer Kagoj', 'সাগরে আরেকটি লঘুচাপ সৃষ্টির আভাস', 'https://www.bhorerkagoj.com/weather/775727', 'দক্ষিণ আন্দামান সাগর ও তৎসংলগ্ন এলাকায় সুস্পষ্ট লঘুচাপ অবস্থান করছে। এটি পশ্চিম-উত্তরপশ্চিম দিকে অগ্রসর ও আরো ঘণীভূত হতে পারে বলে ...', '৪৫ মিনিট আগে', '2025-11-24 06:09:42'),
(22, 1, 'Bhorer Kagoj', 'রাজধানীতে বেড়েছে শীতের আমেজ', 'https://www.bhorerkagoj.com/weather/775726', 'রাজধানী ঢাকায় আজ সোমবার সকালে শীতের হালকা আমেজ আরো কিছুটা অনুভূত হয়েছে। সঙ্গে ছিল হালকা কুয়াশা। রোববার ঢাকার সর্বনিম্ন তাপমাত্রা ছিল ...', '২ ঘণ্টা আগে', '2025-11-24 06:09:42'),
(23, 1, 'Bhorer Kagoj', 'ঢাকা ছাড়লেন ভুটানের প্রধানমন্ত্রী শেরিং তোবগে', 'https://www.bhorerkagoj.com/national/775725', 'তিন দিনের রাষ্ট্রীয় সফর শেষে ঢাকা ত্যাগ করেছেন ভুটানের প্রধানমন্ত্রী শেরিং তোবগে। তিনি সোমবার (২৪ নভেম্বর) সকালে ঢাকা ছাড়েন। এর আগে ...', '২ ঘণ্টা আগে', '2025-11-24 06:09:42'),
(24, 1, 'Bhorer Kagoj', '২৭ নভেম্বর ফুলকোর্ট সভা ডেকেছেন প্রধান বিচারপতি', 'https://www.bhorerkagoj.com/law-justice/775724', 'সুপ্রিম কোর্টের আপিল ও হাইকোর্ট বিভাগের সব বিচারপতিদের অংশগ্রহণে ফুলকোর্ট সভা ডেকেছেন প্রধান বিচারপতি ড. সৈয়দ রেফাত আহমেদ। আগামী ২৭ ...', '২ ঘণ্টা আগে', '2025-11-24 06:09:42'),
(25, 1, 'Bhorer Kagoj', 'হাইকোর্টের পূর্ণাঙ্গ রায় মেজর সিনহা হত্যার মূল পরিকল্পনাকারী ওসি প্রদীপ, গুলি করেন লিয়াকত', 'https://www.bhorerkagoj.com/national/775723', 'পুলিশের টেকনাফ থানার সাবেক ওসি প্রদীপ কুমার দাশ মেজর (অব.) সিনহা মো. রাশেদ খান হত্যাকাণ্ডের মূল পরিকল্পনাকারী (মাস্টারমাইন্ড)। আর সাবেক ...', '১৪ ঘণ্টা আগে', '2025-11-24 06:09:42'),
(26, 2, 'fffff', 'ffff', 'fffff', 'fffff', 'fff', '2025-11-24 06:39:16');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `final_table`
--
ALTER TABLE `final_table`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `latest_news`
--
ALTER TABLE `latest_news`
  ADD PRIMARY KEY (`id`),
  ADD KEY `ix_latest_news_id` (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `final_table`
--
ALTER TABLE `final_table`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `latest_news`
--
ALTER TABLE `latest_news`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
