CREATE TABLE Branches (BranchName TEXT PRIMARY KEY);
CREATE TABLE Members (
    GlobalMemberID INTEGER PRIMARY KEY,
    MemberName TEXT NOT NULL,
    Age INTEGER CHECK(Age >= 0),
    HeightCM REAL,
    WeightKG REAL
);
CREATE TABLE Trainers (
    TrainerID INTEGER PRIMARY KEY,
    TrainerName TEXT NOT NULL,
    BranchName TEXT NOT NULL,
    FOREIGN KEY (BranchName) REFERENCES Branches(BranchName)
);
CREATE TABLE MemberRegistrations (
    MemberID INTEGER PRIMARY KEY,
    GlobalMemberID INTEGER NOT NULL,
    BranchName TEXT NOT NULL,
    MembershipType TEXT CHECK (
        MembershipType IN ('Basic', 'Premium', 'Student', 'Corporate')
    ),
    JoinDate DATE NOT NULL,
    MonthlyVisits INTEGER DEFAULT 0 CHECK (MonthlyVisits >= 0),
    FitnessGoal TEXT,
    PaymentMethod TEXT,
    FOREIGN KEY (GlobalMemberID) REFERENCES Members(GlobalMemberID),
    FOREIGN KEY (BranchName) REFERENCES Branches(BranchName)
);
CREATE TABLE MemberTrainers (
    MemberID INTEGER NOT NULL,
    TrainerID INTEGER NOT NULL,
    PRIMARY KEY (MemberID, TrainerID),
    FOREIGN KEY (MemberID) REFERENCES MemberRegistrations(MemberID),
    FOREIGN KEY (TrainerID) REFERENCES Trainers(TrainerID)
);
CREATE TABLE MemberContacts (
    GlobalMemberID INTEGER NOT NULL,
    PhoneNumber TEXT NOT NULL,
    FOREIGN KEY (GlobalMemberID) REFERENCES Members(GlobalMemberID)
);