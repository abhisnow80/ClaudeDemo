# Process Definition Document (PDD)
## UIBank Loan Application Automation

**Document Version:** 1.0  
**Date:** August 22, 2026  
**Author:** RPA Team  
**Project:** ClaudeDemo - UIBank Loan Application Bot  

---

## 1. Executive Summary

### 1.1 Process Overview
This document defines the automated process for submitting loan applications to UIBank's online platform (https://uibank.uipath.com/loans/apply). The RPA bot will read loan application data from an Excel file, navigate to the UIBank website, fill in the required fields, submit the application, and capture the result.

### 1.2 Business Objectives
- **Efficiency:** Reduce manual data entry time from 5-10 minutes per application to under 1 minute
- **Accuracy:** Eliminate human errors in data transcription
- **Scalability:** Process multiple loan applications in batch mode
- **Audit Trail:** Maintain logs of all submissions with timestamps and results

### 1.3 Scope
**In Scope:**
- Reading loan application data from Excel (TestData.xlsx)
- Navigating to UIBank loan application page
- Filling all required form fields
- Submitting the application
- Capturing confirmation or error messages
- Logging execution results

**Out of Scope:**
- Credit score verification
- Document upload/attachment handling
- Post-submission follow-up processes
- Application status tracking after submission

---

## 2. Process Flow

### 2.1 High-Level Process Steps

```
START
  ↓
1. Initialize Bot
  ↓
2. Read Configuration (Config.xlsx)
  ↓
3. Read Test Data (TestData.xlsx)
  ↓
4. FOR EACH Application Record
  ↓
5.   Open Browser → Navigate to UIBank
  ↓
6.   Fill Personal Information
  ↓
7.   Fill Loan Details
  ↓
8.   Fill Employment Information
  ↓
9.   Fill Address Information
  ↓
10.  Click Submit Button
  ↓
11.  Capture Result (Success/Error)
  ↓
12.  Log Transaction Result
  ↓
13.  Close Browser
  ↓
14. NEXT Application
  ↓
15. Generate Summary Report
  ↓
END
```

### 2.2 Detailed Process Description

#### Step 1-3: Initialization
- Bot reads configuration settings (URL, timeouts, retry counts)
- Bot loads test data containing loan application information
- Bot initializes logging mechanism

#### Step 4-14: Main Processing Loop
For each row in the test data:
1. **Open Browser:** Launch Chrome/Edge browser
2. **Navigate:** Go to https://uibank.uipath.com/loans/apply
3. **Personal Information:**
   - Enter First Name
   - Enter Last Name
   - Enter Email Address
   - Enter Phone Number
4. **Loan Details:**
   - Enter Loan Amount
   - Select Loan Purpose (dropdown)
   - Enter Loan Term (months)
5. **Employment Information:**
   - Select Employment Status
   - Enter Annual Income
6. **Address Information:**
   - Enter Street Address
   - Enter City
   - Select State (dropdown)
   - Enter ZIP Code
7. **Submit:** Click the Submit button
8. **Capture Result:** Read confirmation message or error
9. **Log:** Record transaction details with timestamp
10. **Cleanup:** Close browser

#### Step 15: Finalization
- Generate summary report with success/failure counts
- Send notification (if configured)

---

## 3. Input Requirements

### 3.1 Configuration File (Config.xlsx)
| Parameter | Description | Example Value |
|-----------|-------------|---------------|
| URL | UIBank loan application URL | https://uibank.uipath.com/loans/apply |
| BrowserType | Browser to use | Chrome |
| Timeout | Page load timeout (seconds) | 30 |
| RetryCount | Number of retries on failure | 3 |
| LogPath | Path for log files | ./Logs/ |

### 3.2 Test Data File (TestData.xlsx)
| Field | Data Type | Required | Example |
|-------|-----------|----------|---------|
| FirstName | Text | Yes | John |
| LastName | Text | Yes | Doe |
| Email | Email | Yes | john.doe@email.com |
| Phone | Text | Yes | (555) 123-4567 |
| LoanAmount | Number | Yes | 50000 |
| LoanPurpose | Text | Yes | Home Improvement |
| LoanTerm | Number | Yes | 60 |
| EmploymentStatus | Text | Yes | Employed |
| AnnualIncome | Number | Yes | 85000 |
| Address | Text | Yes | 123 Main Street |
| City | Text | Yes | New York |
| State | Text | Yes | NY |
| ZipCode | Text | Yes | 10001 |

---

## 4. Output & Results

### 4.1 Expected Outputs
- **Success Confirmation:** "Application submitted successfully" message with reference number
- **Error Messages:** Specific error text (e.g., "Invalid email format", "Loan amount exceeds limit")
- **Log File:** Transaction-level execution logs with timestamps
- **Summary Report:** Excel/CSV file with processing results

### 4.2 Result Codes
| Code | Description |
|------|-------------|
| SUCCESS | Application submitted successfully |
| VALIDATION_ERROR | Form validation failed |
| NETWORK_ERROR | Connection or timeout issue |
| ELEMENT_NOT_FOUND | UI element not located |
| BUSINESS_EXCEPTION | Business rule violation |

---

## 5. Exception Scenarios

### 5.1 Technical Exceptions
| Exception | Handling Strategy |
|-----------|-------------------|
| Website down/unavailable | Retry 3 times with 10-second delay, then skip and log |
| Element not found | Take screenshot, retry with alternative selector, log error |
| Browser crash | Restart browser, retry current transaction |
| Timeout | Increase timeout dynamically, retry operation |

### 5.2 Business Exceptions
| Exception | Handling Strategy |
|-----------|-------------------|
| Invalid loan amount | Log as business exception, skip record, continue |
| Missing required field | Log validation error, skip record, continue |
| Duplicate application | Capture error message, log, continue |
| Email format invalid | Log validation error, skip record, continue |

---

## 6. Business Rules

### 6.1 Validation Rules
- **Loan Amount:** Must be between $1,000 and $500,000
- **Loan Term:** Must be between 12 and 360 months
- **Email:** Must be valid email format
- **Phone:** Must be valid US phone format
- **Annual Income:** Must be greater than 0
- **ZIP Code:** Must be 5 digits

### 6.2 Processing Rules
- Process records sequentially (no parallel processing)
- Skip invalid records and continue with next
- Maximum 3 retry attempts per transaction
- Close browser after each transaction (clean state)
- Log all activities regardless of success/failure

---

## 7. Prerequisites and Assumptions

### 7.1 Prerequisites
- UiPath Studio installed (version 2024.10 or later)
- Windows operating system (Windows 10/11 or Windows Server)
- Chrome or Edge browser installed
- Internet connectivity
- Valid test data in TestData.xlsx
- Write permissions for log directory

### 7.2 Assumptions
- UIBank website structure remains consistent
- All form fields are accessible and do not require authentication
- No CAPTCHA or anti-bot mechanisms in place
- Form submission provides clear success/error feedback
- Browser runs in normal (non-headless) mode for debugging

---

## 8. Performance Metrics

### 8.1 Key Performance Indicators (KPIs)
- **Processing Time:** Average 45-60 seconds per application
- **Success Rate:** Target >95% for valid data
- **Error Rate:** <5% for properly formatted input data
- **Throughput:** 50-80 applications per hour

### 8.2 SLA Requirements
- Bot availability: 99% during business hours
- Maximum execution time: 2 minutes per transaction
- Log retention: 90 days

---

## 9. Stakeholders

| Role | Name/Department | Responsibility |
|------|----------------|----------------|
| Process Owner | Loan Operations | Process approval and monitoring |
| RPA Developer | RPA Team | Bot development and maintenance |
| Business Analyst | Business Analysis | Requirements gathering and validation |
| IT Support | IT Operations | Infrastructure and access management |

---

## 10. Glossary

| Term | Definition |
|------|------------|
| RPA | Robotic Process Automation |
| Bot | Automated software agent |
| Selector | UI element identifier in UiPath |
| XAML | Workflow definition file format |
| Transaction | Single loan application submission |
| Business Exception | Validation or rule violation error |
| System Exception | Technical or infrastructure error |

---

## 11. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-08-22 | RPA Team | Initial document creation |

---

**Document Status:** Approved  
**Next Review Date:** 2026-11-22
