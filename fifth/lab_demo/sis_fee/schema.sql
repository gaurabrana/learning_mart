-- Model College SIS: the same script as Lab 11 (tables + sample data). Run it once in phpMyAdmin → SQL.

DROP DATABASE IF EXISTS model_college_sis;
CREATE DATABASE model_college_sis CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE model_college_sis;

CREATE TABLE teacher (                              -- 1 (no FKs: created first)
  teacher_id   VARCHAR(10) NOT NULL,
  name         VARCHAR(60) NOT NULL,
  department   VARCHAR(40),
  PRIMARY KEY (teacher_id)
) ENGINE=InnoDB;

CREATE TABLE programme (                            -- 2 (optional 1:1 -> NULL + UNIQUE)
  programme_code  VARCHAR(5)  NOT NULL,
  name            VARCHAR(80) NOT NULL,
  years           TINYINT     NOT NULL,
  coordinator_id  VARCHAR(10) NULL,
  PRIMARY KEY (programme_code),
  UNIQUE KEY uq_programme_coordinator (coordinator_id),
  CONSTRAINT fk_programme_teacher FOREIGN KEY (coordinator_id) REFERENCES teacher (teacher_id)
) ENGINE=InnoDB;

CREATE TABLE student (                              -- 3
  student_id      VARCHAR(10)  NOT NULL,
  name            VARCHAR(60)  NOT NULL,
  dob             DATE,
  phone           VARCHAR(15),
  address         VARCHAR(100),
  programme_code  VARCHAR(5)   NOT NULL,
  PRIMARY KEY (student_id),
  CONSTRAINT fk_student_programme FOREIGN KEY (programme_code) REFERENCES programme (programme_code)
) ENGINE=InnoDB;

CREATE TABLE guardian (                             -- 4 (a student has 1..* guardians)
  guardian_id  INT          NOT NULL AUTO_INCREMENT,
  name         VARCHAR(60)  NOT NULL,
  phone        VARCHAR(15)  NOT NULL,
  relation     VARCHAR(20),
  student_id   VARCHAR(10)  NOT NULL,
  PRIMARY KEY (guardian_id),
  CONSTRAINT fk_guardian_student FOREIGN KEY (student_id) REFERENCES student (student_id)
) ENGINE=InnoDB;

CREATE TABLE course (                               -- 5
  course_code     VARCHAR(10) NOT NULL,
  title           VARCHAR(80) NOT NULL,
  credit          TINYINT     NOT NULL,
  semester        TINYINT     NOT NULL,
  programme_code  VARCHAR(5)  NOT NULL,
  teacher_id      VARCHAR(10) NOT NULL,
  PRIMARY KEY (course_code),
  CONSTRAINT fk_course_programme FOREIGN KEY (programme_code) REFERENCES programme (programme_code),
  CONSTRAINT fk_course_teacher   FOREIGN KEY (teacher_id) REFERENCES teacher (teacher_id)
) ENGINE=InnoDB;

CREATE TABLE prerequisite (                         -- 6 (unary M:N: both FKs -> course)
  course_code  VARCHAR(10) NOT NULL,
  prereq_code  VARCHAR(10) NOT NULL,
  min_grade    CHAR(2),
  PRIMARY KEY (course_code, prereq_code),
  CONSTRAINT fk_prereq_course   FOREIGN KEY (course_code) REFERENCES course (course_code),
  CONSTRAINT fk_prereq_required FOREIGN KEY (prereq_code) REFERENCES course (course_code)
) ENGINE=InnoDB;

CREATE TABLE enrolment (                            -- 7 (year = BS year, e.g. 2083)
  student_id   VARCHAR(10) NOT NULL,
  course_code  VARCHAR(10) NOT NULL,
  year         SMALLINT    NOT NULL,
  semester     TINYINT     NOT NULL,
  PRIMARY KEY (student_id, course_code, year),
  CONSTRAINT fk_enrol_student FOREIGN KEY (student_id)  REFERENCES student (student_id),
  CONSTRAINT fk_enrol_course  FOREIGN KEY (course_code) REFERENCES course (course_code)
) ENGINE=InnoDB;

CREATE TABLE exam_type (                            -- 8
  exam_type  VARCHAR(10)  NOT NULL,
  name       VARCHAR(30)  NOT NULL,
  weight     DECIMAL(4,2) NOT NULL,
  PRIMARY KEY (exam_type)
) ENGINE=InnoDB;

CREATE TABLE marks (                                -- 9 (ternary)
  student_id   VARCHAR(10)  NOT NULL,
  course_code  VARCHAR(10)  NOT NULL,
  exam_type    VARCHAR(10)  NOT NULL,
  marks        DECIMAL(5,2) NOT NULL CHECK (marks BETWEEN 0 AND 100),
  PRIMARY KEY (student_id, course_code, exam_type),
  CONSTRAINT fk_marks_student  FOREIGN KEY (student_id)  REFERENCES student (student_id),
  CONSTRAINT fk_marks_course   FOREIGN KEY (course_code) REFERENCES course (course_code),
  CONSTRAINT fk_marks_examtype FOREIGN KEY (exam_type)   REFERENCES exam_type (exam_type)
) ENGINE=InnoDB;

CREATE TABLE fee_invoice (                          -- 10
  invoice_no  VARCHAR(12)   NOT NULL,
  student_id  VARCHAR(10)   NOT NULL,
  semester    TINYINT       NOT NULL,
  amount      DECIMAL(10,2) NOT NULL CHECK (amount >= 0),
  due_date    DATE          NOT NULL,
  PRIMARY KEY (invoice_no),
  CONSTRAINT fk_invoice_student FOREIGN KEY (student_id) REFERENCES student (student_id)
) ENGINE=InnoDB;

CREATE TABLE payment (                              -- 11
  payment_id  INT           NOT NULL AUTO_INCREMENT,
  invoice_no  VARCHAR(12)   NOT NULL,
  amount      DECIMAL(10,2) NOT NULL CHECK (amount > 0),
  method      ENUM('cash','eSewa','Khalti','bank') NOT NULL,
  paid_on     DATE          NOT NULL,
  PRIMARY KEY (payment_id),
  CONSTRAINT fk_payment_invoice FOREIGN KEY (invoice_no) REFERENCES fee_invoice (invoice_no)
) ENGINE=InnoDB;

CREATE TABLE exam_form (                            -- 12 (status = Lab 15 states)
  form_id     INT         NOT NULL AUTO_INCREMENT,
  student_id  VARCHAR(10) NOT NULL,
  semester    TINYINT     NOT NULL,
  status      ENUM('draft','submitted','accepted','rejected') NOT NULL DEFAULT 'draft',
  PRIMARY KEY (form_id),
  CONSTRAINT fk_examform_student FOREIGN KEY (student_id) REFERENCES student (student_id)
) ENGINE=InnoDB;
INSERT INTO teacher VALUES ('T01','Hari Sharma','IT'), ('T02','Gita Poudel','Management'),
  ('T03','Ramesh Adhikari','Accounting');
INSERT INTO programme VALUES ('BIM','Bachelor of Information Management',4,'T01'),
  ('BBA','Bachelor of Business Administration',4,'T02'), ('BBS','Bachelor of Business Studies',4,'T03');
INSERT INTO student VALUES
  ('MC1001','Sita Gurung','2004-02-11','9846012345','Lakeside, Pokhara','BIM'),
  ('MC1142','Ram Gurung','2004-07-27','9856023456','Bagar, Pokhara','BIM'),
  ('MC1203','Anita Thapa','2003-11-02','9806634567','Syangja','BBA');
INSERT INTO guardian VALUES (1,'Krishna Gurung','9846099999','father','MC1001'),
  (2,'Maya Gurung','9856088888','mother','MC1001'), (3,'Bal Bahadur Gurung','9846077777','father','MC1142'),
  (4,'Sarita Thapa','9806655555','mother','MC1203');
INSERT INTO course VALUES ('IT220','Database Management System',3,4,'BIM','T01'),
  ('IT242','Software Design and Development',3,5,'BIM','T01'),
  ('MGT211','Business Communication',3,2,'BBA','T02');
INSERT INTO prerequisite VALUES ('IT242','IT220','C');
INSERT INTO enrolment VALUES ('MC1001','IT242',2083,5), ('MC1142','IT242',2083,5), ('MC1203','MGT211',2083,2);
INSERT INTO exam_type VALUES ('INT','Internal',0.40), ('FIN','Final',0.60);
INSERT INTO marks VALUES ('MC1001','IT242','INT',34), ('MC1142','IT242','INT',29);
INSERT INTO fee_invoice VALUES ('INV-622','MC1001',5,30000,'2026-11-13'),
  ('INV-5521','MC1142',5,45000,'2026-08-31'), ('INV-640','MC1203',2,28000,'2026-11-13');
INSERT INTO payment VALUES (901,'INV-5521',45000,'eSewa','2026-08-28'), (902,'INV-640',20000,'cash','2026-11-10');
INSERT INTO exam_form VALUES (1,'MC1001',5,'draft'), (2,'MC1142',5,'submitted');
