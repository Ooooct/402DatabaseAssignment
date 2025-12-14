ALTER TABLE Members
ADD COLUMN EmergencyContact TEXT;
UPDATE Members
SET EmergencyContact = '+447000000001'
WHERE GlobalMemberID = 1;
UPDATE Members
SET EmergencyContact = '+447000000002'
WHERE GlobalMemberID = 2;
UPDATE Members
SET EmergencyContact = '+447000000003'
WHERE GlobalMemberID = 3;
UPDATE Members
SET EmergencyContact = '+447000000004'
WHERE GlobalMemberID = 4;
UPDATE Members
SET EmergencyContact = '+447000000005'
WHERE GlobalMemberID = 5;