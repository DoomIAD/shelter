# Evan Stone and David Adams
from database.database import get_db

def autofill_animals():
    db = get_db()
    db.executescript("""
        
PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;



-- =========================================
-- 2. USERS
-- =========================================

-- Password hashes below are placeholders for development.
-- Replace them with actual securely generated password hashes
-- before using this database in production.

INSERT INTO Users
(user_id, role_id, first_name, last_name, email, password_hash, phone)
VALUES
(1, 1, 'John', 'Smith', 'john.smith@example.com',
 'dev_hash_user1', '4175550101'),

(2, 1, 'Emily', 'Johnson', 'emily.johnson@example.com',
 'dev_hash_user2', '4175550102'),

(3, 1, 'Michael', 'Brown', 'michael.brown@example.com',
 'dev_hash_user3', '4175550103'),

(4, 2, 'Sarah', 'Wilson', 'admin@example.com',
 'dev_hash_admin', '4175550104');


-- =========================================
-- 3. ANIMALS
-- =========================================

INSERT INTO Animals
(animal_id, type, name, breed, age_months, size, sex,
 description, status, image_path)
VALUES

(1, 'Dog', 'Max', 'Golden Retriever', 24, 'Large', 'Male',
 'Friendly and energetic dog who loves playing fetch.',
 'available', 'jpg'),

(2, 'Dog', 'Bella', 'Labrador Retriever', 36, 'Large', 'Female',
 'Gentle and affectionate dog, great with children.',
 'available', 'jpg'),

(3, 'Dog', 'Charlie', 'Beagle', 18, 'Medium', 'Male',
 'Curious and playful dog with a strong sense of smell.',
 'available', 'jpg'),

(4, 'Dog', 'Luna', 'German Shepherd', 48, 'Large', 'Female',
 'Intelligent and loyal dog who enjoys outdoor activities.',
 'available', 'jpg'),

(5, 'Dog', 'Rocky', 'Bulldog', 60, 'Medium', 'Male',
 'Calm and affectionate dog who enjoys relaxing.',
 'adopted', 'jpg'),

(6, 'Cat', 'Milo', 'Domestic Shorthair', 12, 'Small', 'Male',
 'Playful kitten who enjoys toys and climbing.',
 'available', 'jpg'),

(7, 'Cat', 'Oliver', 'Maine Coon', 30, 'Large', 'Male',
 'Gentle giant who enjoys attention and companionship.',
 'available', 'jpg'),

(8, 'Cat', 'Lucy', 'Siamese', 24, 'Small', 'Female',
 'Vocal and affectionate cat who enjoys human company.',
 'available', 'jpg'),

(9, 'Cat', 'Nala', 'Persian', 42, 'Medium', 'Female',
 'Quiet indoor cat who enjoys comfortable spaces.',
 'available', 'jpg'),

(10, 'Cat', 'Simba', 'Bengal', 18, 'Medium', 'Male',
 'Active and curious cat who loves interactive toys.',
 'adopted', 'jpg'),

(11, 'Rabbit', 'Coco', 'Holland Lop', 8, 'Small', 'Female',
 'Sweet rabbit who enjoys gentle handling.',
 'available', 'jpg'),

(12, 'Rabbit', 'Thumper', 'Netherland Dwarf', 14, 'Small', 'Male',
 'Energetic rabbit who enjoys exploring.',
 'available', 'jpg'),

(13, 'Rabbit', 'Daisy', 'Lionhead', 20, 'Small', 'Female',
 'Friendly rabbit with a playful personality.',
 'available', 'jpg'),

(14, 'Bird', 'Kiwi', 'Budgerigar', 10, 'Small', 'Male',
 'Social bird who enjoys singing and interacting.',
 'available', 'jpg'),

(15, 'Bird', 'Sunny', 'Cockatiel', 24, 'Small', 'Female',
 'Friendly bird who enjoys sitting on shoulders.',
 'available', 'jpg'),

(16, 'Guinea Pig', 'Peanut', 'American', 6, 'Small', 'Male',
 'Gentle guinea pig who enjoys vegetables.',
 'available', 'jpg'),

(17, 'Guinea Pig', 'Mochi', 'Abyssinian', 12, 'Small', 'Female',
 'Curious guinea pig with a playful personality.',
 'available', 'jpg'),

(18, 'Dog', 'Buddy', 'Poodle', 15, 'Medium', 'Male',
 'Intelligent dog who enjoys learning new tricks.',
 'available', 'jpg'),

(19, 'Cat', 'Chloe', 'Ragdoll', 36, 'Medium', 'Female',
 'Relaxed and affectionate cat who enjoys cuddling.',
 'available', 'jpg'),

(20, 'Dog', 'Duke', 'Boxer', 28, 'Large', 'Male',
 'Energetic and friendly dog who loves exercise.',
 'available', 'jpg');


-- =========================================
-- 4. MEDICAL RECORDS
-- =========================================

INSERT INTO MedicalRecords
(record_id, animal_id, vaccinations, is_spayed_neutered,
 dietary_needs, behavior, special_care)
VALUES

(1, 1, 'Rabies, DHPP, Bordetella', 1,
 'Standard adult dog food twice daily.',
 'Friendly, energetic, good with children.',
 'Regular exercise recommended.'),

(2, 2, 'Rabies, DHPP, Bordetella', 1,
 'High-quality adult dog food.',
 'Gentle, affectionate, social.',
 'Monitor weight and maintain regular exercise.'),

(3, 3, 'Rabies, DHPP', 1,
 'Standard adult dog food.',
 'Playful, curious, occasionally stubborn.',
 'Requires regular walks and mental stimulation.'),

(4, 4, 'Rabies, DHPP, Bordetella', 1,
 'High-protein adult dog food.',
 'Intelligent, loyal, protective.',
 'Benefits from structured training.'),

(5, 5, 'Rabies, DHPP', 1,
 'Weight-management dog food.',
 'Calm, affectionate, relaxed.',
 'Monitor breathing and avoid excessive heat.'),

(6, 6, 'Rabies, FVRCP', 0,
 'Kitten food appropriate for growth.',
 'Playful, curious, friendly.',
 'Requires kitten vaccination boosters.'),

(7, 7, 'Rabies, FVRCP', 1,
 'High-quality adult cat food.',
 'Gentle, social, affectionate.',
 'Regular grooming recommended.'),

(8, 8, 'Rabies, FVRCP', 1,
 'Standard adult cat food.',
 'Vocal, affectionate, social.',
 'Benefits from daily interaction.'),

(9, 9, 'Rabies, FVRCP', 1,
 'Persian-specific dry and wet food.',
 'Quiet, relaxed, affectionate.',
 'Daily coat grooming and eye cleaning required.'),

(10, 10, 'Rabies, FVRCP', 1,
 'High-protein cat food.',
 'Active, curious, playful.',
 'Provide enrichment and climbing opportunities.'),

(11, 11, 'None recorded', 0,
 'Unlimited timothy hay and fresh leafy greens.',
 'Gentle, friendly, slightly shy.',
 'Monitor dental health and provide chew toys.'),

(12, 12, 'None recorded', 1,
 'Timothy hay, pellets, and fresh vegetables.',
 'Energetic, curious.',
 'Requires daily exercise and nail trimming.'),

(13, 13, 'None recorded', 0,
 'Unlimited hay and fresh vegetables.',
 'Friendly, playful.',
 'Regular grooming required due to long fur.'),

(14, 14, 'Avian polyomavirus', 0,
 'Budgie seed mix, pellets, and fresh vegetables.',
 'Social, vocal, active.',
 'Requires regular cage cleaning and social interaction.'),

(15, 15, 'Avian polyomavirus', 1,
 'Cockatiel pellets, seeds, and fresh vegetables.',
 'Friendly, calm, social.',
 'Provide regular interaction and wing health checks.'),

(16, 16, 'None recorded', 0,
 'Vitamin C-rich vegetables and unlimited hay.',
 'Gentle, social.',
 'Daily vitamin C intake is essential.'),

(17, 17, 'None recorded', 1,
 'Guinea pig pellets, hay, and fresh vegetables.',
 'Curious, playful.',
 'Regular grooming and vitamin C supplementation.'),

(18, 18, 'Rabies, DHPP, Bordetella', 1,
 'Standard adult dog food.',
 'Intelligent, friendly, trainable.',
 'Regular exercise and mental stimulation.'),

(19, 19, 'Rabies, FVRCP', 1,
 'High-quality adult cat food.',
 'Relaxed, affectionate, gentle.',
 'Regular brushing recommended.'),

(20, 20, 'Rabies, DHPP, Bordetella', 0,
 'High-quality adult dog food.',
 'Energetic, friendly, playful.',
 'Requires daily exercise and consistent training.');

-- =========================================
-- 1. ADOPTION APPLICATIONS
-- =========================================

-- User IDs:
-- 1 = John Smith
-- 2 = Emily Johnson
-- 3 = Michael Brown
-- 4 = Sarah Wilson (Admin)

INSERT INTO AdoptionApplications
(adopt_id, user_id, animal_id, address_line, city, state,
 zip_code, phone, living_situation, pet_experience,
 additional_info, status, reviewed_by, reviewed_at, notes)
VALUES

(1, 1, 1, '125 Oak Street', 'Springfield', 'MO',
 '65804', '4175550101', 'House with fenced backyard',
 'I have owned dogs for over 10 years.',
 'I have two children who love animals.',
 'approved', 4, '2026-10-15 10:30:00',
 'Approved after reviewing the application.'),

(2, 2, 6, '450 Maple Avenue', 'Springfield', 'MO',
 '65807', '4175550102', 'Apartment',
 'I have experience caring for indoor cats.',
 'I work from home and can provide plenty of attention.',
 'pending', NULL, NULL, NULL),

(3, 3, 8, '782 Pine Road', 'Nixa', 'MO',
 '65714', '4175550103', 'House',
 'I previously owned two cats.',
 'Looking for a companion animal.',
 'approved', 4, '2026-10-18 14:00:00',
 'Good living environment and previous experience.'),

(4, 1, 11, '125 Oak Street', 'Springfield', 'MO',
 '65804', '4175550101', 'House with dedicated indoor pet area',
 'I have experience caring for rabbits.',
 'I have prepared an indoor enclosure.',
 'pending', NULL, NULL, NULL),

(5, 2, 2, '450 Maple Avenue', 'Springfield', 'MO',
 '65807', '4175550102', 'Apartment',
 'I have experience with small and large dogs.',
 'My apartment allows large dogs.',
 'rejected', 4, '2026-10-20 09:15:00',
 'Housing restrictions need to be verified before approval.'),

(6, 3, 14, '782 Pine Road', 'Nixa', 'MO',
 '65714', '4175550103', 'House',
 'I have owned birds for several years.',
 'I have a suitable bird cage and supplies.',
 'approved', 4, '2026-10-22 11:45:00',
 'Applicant has relevant bird care experience.'),

(7, 1, 19, '125 Oak Street', 'Springfield', 'MO',
 '65804', '4175550101', 'House',
 'I have experience with indoor cats.',
 'I would like to adopt a calm companion.',
 'pending', NULL, NULL, NULL),

(8, 2, 16, '450 Maple Avenue', 'Springfield', 'MO',
 '65807', '4175550102', 'Apartment',
 'I have previously cared for guinea pigs.',
 'I have an enclosure ready.',
 'approved', 4, '2026-10-25 15:20:00',
 'Suitable living arrangements.'),

(9, 3, 18, '782 Pine Road', 'Nixa', 'MO',
 '65714', '4175550103', 'House with fenced yard',
 'I have trained and cared for dogs.',
 'I enjoy taking dogs on daily walks.',
 'pending', NULL, NULL, NULL),

(10, 1, 12, '125 Oak Street', 'Springfield', 'MO',
 '65804', '4175550101', 'House',
 'I have experience with rabbits.',
 'I can provide daily supervised exercise.',
 'rejected', 4, '2026-10-27 13:00:00',
 'Additional housing arrangements required.');


-- =========================================
-- 2. VOLUNTEER OPPORTUNITIES
-- =========================================

INSERT INTO VolunteerOpportunities
(opportunity_id, title, description)
VALUES

(1, 'Animal Care Assistant',
 'Help staff with feeding, grooming, cleaning enclosures, and providing daily care to shelter animals.'),

(2, 'Dog Walking',
 'Take shelter dogs on supervised walks to provide exercise, enrichment, and socialization.'),

(3, 'Cat Socialization',
 'Spend time with shelter cats through play, grooming, and positive human interaction.'),

(4, 'Shelter Cleaning',
 'Assist with cleaning animal enclosures, washing bedding, and maintaining a sanitary environment.'),

(5, 'Adoption Event Assistant',
 'Help organize adoption events, greet visitors, answer questions, and assist potential adopters.'),

(6, 'Administrative Support',
 'Assist shelter staff with paperwork, data entry, scheduling, and general administrative tasks.');


-- =========================================
-- 3. VOLUNTEER SHIFTS
-- =========================================

INSERT INTO VolunteerShifts
(shift_id, opportunity_id, shift_date, time_start, time_end, capacity)
VALUES

(1, 1, '2026-12-01', '08:00', '12:00', 3),
(2, 1, '2026-12-02', '13:00', '17:00', 3),

(3, 2, '2026-12-03', '08:00', '11:00', 4),
(4, 2, '2026-12-04', '15:00', '18:00', 4),

(5, 3, '2026-12-05', '09:00', '12:00', 2),
(6, 3, '2026-12-06', '13:00', '16:00', 2),

(7, 4, '2026-12-07', '08:00', '12:00', 3),
(8, 4, '2026-12-08', '13:00', '17:00', 3),

(9, 5, '2026-12-12', '09:00', '15:00', 5),
(10, 5, '2026-12-13', '09:00', '15:00', 5),

(11, 6, '2026-12-14', '10:00', '14:00', 2),
(12, 6, '2026-12-15', '10:00', '14:00', 2);


-- =========================================
-- 4. VOLUNTEER APPLICATIONS
-- =========================================

INSERT INTO VolunteerApplications
(volunteer_id, user_id, shift_id, application_info,
 status, reviewed_by, reviewed_at, notes)
VALUES

(1, 1, 1,
 'I have experience caring for dogs and cats. I am available to help with feeding and cleaning.',
 'approved', 4, '2026-11-01 09:00:00',
 'Approved. Previous animal care experience.'),

(2, 2, 3,
 'I enjoy walking dogs and have experience handling large breeds.',
 'approved', 4, '2026-11-01 10:00:00',
 'Approved for dog walking.'),

(3, 3, 5,
 'I would like to help socialize cats. I have owned cats for many years.',
 'pending', NULL, NULL,
 NULL),

(4, 1, 9,
 'I can help with visitor assistance and adoption event organization.',
 'approved', 4, '2026-11-02 11:00:00',
 'Approved for adoption event assistance.'),

(5, 2, 7,
 'I am comfortable cleaning animal enclosures and maintaining sanitation.',
 'pending', NULL, NULL,
 NULL),

(6, 3, 11,
 'I have administrative experience and can assist with data entry and scheduling.',
 'approved', 4, '2026-11-03 14:30:00',
 'Approved for administrative support.'),

(7, 1, 4,
 'I would like to help walk dogs during the afternoon shift.',
 'rejected', 4, '2026-11-04 08:30:00',
 'Shift application was not approved due to scheduling conflicts.'),

(8, 2, 6,
 'I enjoy spending time with cats and helping them become comfortable around people.',
 'pending', NULL, NULL,
 NULL),

(9, 3, 8,
 'I am willing to assist with general shelter cleaning tasks.',
 'approved', 4, '2026-11-05 12:00:00',
 'Approved for shelter cleaning.'),

(10, 1, 12,
 'I can help with administrative tasks and general office organization.',
 'pending', NULL, NULL,
 NULL);


-- =========================================
-- 5. CONTACT MESSAGES
-- =========================================

INSERT INTO ContactMessages
(message_id, name, email, subject, message, status)
VALUES

(1, 'David Miller', 'david.miller@example.com',
 'Adoption Process',
 'I am interested in adopting a dog. Could you explain the adoption process and any associated fees?',
 'new'),

(2, 'Jessica Taylor', 'jessica.taylor@example.com',
 'Volunteer Information',
 'I would like to volunteer at the shelter. What requirements do I need to meet before applying?',
 'read'),

(3, 'Robert Anderson', 'robert.anderson@example.com',
 'Animal Availability',
 'Is Max still available for adoption? I would like to schedule a visit.',
 'responded'),

(4, 'Amanda Thomas', 'amanda.thomas@example.com',
 'Donation Inquiry',
 'I would like to donate pet food and supplies. What items does the shelter currently need?',
 'new'),

(5, 'Christopher White', 'christopher.white@example.com',
 'Medical Records',
 'I recently adopted an animal and would like to request a copy of its medical history.',
 'responded'),

(6, 'Sophia Martinez', 'sophia.martinez@example.com',
 'Volunteer Schedule',
 'Are there any weekend volunteer opportunities available?',
 'read'),

(7, 'Daniel Harris', 'daniel.harris@example.com',
 'Adoption Follow-up',
 'I submitted an adoption application last week and would like to know if there are any updates.',
 'new'),

(8, 'Olivia Clark', 'olivia.clark@example.com',
 'General Question',
 'Does the shelter accept donations of blankets, towels, and unopened pet food?',
 'new');


COMMIT;

    """)

