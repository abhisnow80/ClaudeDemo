# Solution Design Document (SDD)
## UIBank Loan Application Automation

**Document Version:** 1.0  
**Date:** August 22, 2026  
**Author:** RPA Team  
**Project:** ClaudeDemo - UIBank Loan Application Bot  

---

## 1. Introduction

### 1.1 Scope of Solution
This document defines the technical solution design for automating the UIBank loan application submission process. The automation will follow a structured RPA design pattern utilizing UiPath Studio. The solution covers:
- System prerequisites & architecture
- Detailed XAML workflow structure
- UI Selectors & Object Repository
- Data structure/variables
- Exception handling, logging & reporting
- Git push and version control

### 1.2 Automation Goal
Create a modular, stable, and highly configurable UiPath workflow that processes a list of loan applications from `TestData.xlsx`, enters them on `https://uibank.uipath.com/loans/apply`, checks the result, updates the Excel file with the application status/reference number, and pushes logs.

---

## 2. Technical Architecture

### 2.1 System Architecture Diagram

```
[TestData.xlsx] ↔ [Config.xlsx]
       │             │
       ▼             ▼
  ┌───────────────────────┐
  │      Main.xaml        │  ◄─── Orchestrates flow & Init
  └──────────┬────────────┘
             │ (Invokes)
             ▼
  ┌───────────────────────┐
  │  LoanApplicationProc  │  ◄─── UI Automation sequence
  └──────────┬────────────┘
             │
      (Interact with UI)
             ▼
    [UIBank Web Browser] 
```

### 2.2 UiPath Studio Configuration
- **Target Framework:** .NET Windows (`Windows`)
- **Expression Language:** VisualBasic
- **Studio Version:** 25.10+
- **Project Type:** Process (modular structure)

### 2.3 Dependencies & Package Versions
- `UiPath.System.Activities`: `[26.6.1]`
- `UiPath.UIAutomation.Activities`: `[26.10.0]`
- `UiPath.Excel.Activities`: `[3.5.3]`
- `UiPath.Testing.Activities`: `[25.10.0]`

---

## 3. Workflow Design Details

The automation is split into two custom workflows:

### 3.1 Main.xaml (Orchestrator)
**Variables:**
- `Config`: `Dictionary(Of String, Object)` — Config key-value pairs
- `TransactionData`: `DataTable` — Data from TestData.xlsx
- `TransactionItem`: `DataRow` — Current loan application record
- `TransactionNumber`: `Int32` — Loop counter (1-based)
- `SystemException`: `Exception` — Catch system/technical errors
- `BusinessException`: `BusinessRuleException` — Catch business validation errors

**Structure:**
1. **Init:** Read `Config.xlsx` sheets (Settings, Constants) and construct `Config` dictionary. Read `TestData.xlsx` into `TransactionData`.
2. **Process Loop:** Iterate over rows in `TransactionData`.
   - Try-Catch Block:
     - **Try:** Invoke `LoanApplicationProcess.xaml` passing `TransactionItem` and `Config` parameters.
     - **Catch (SystemException):** Log critical system errors, capture screenshot, retry current item up to MaxRetries times.
     - **Catch (BusinessException):** Log business violation, mark row as "Failed" status, continue to next item.
3. **End Process:** Close open applications, write final run report, exit.

### 3.2 LoanApplicationProcess.xaml (Worker)
**Arguments (In):**
- `in_TransactionItem`: `DataRow` — Current transaction data
- `in_Config`: `Dictionary(Of String, Object)` — Configuration settings

**Arguments (Out):**
- `out_Status`: `String` — SUCCESS/FAILURE
- `out_LoanID`: `String` — Application reference number
- `out_ErrorMessage`: `String` — Error details if failed

**Structure:**
1. **Open Browser:** Launch Chrome/Edge to UIBank URL
2. **Fill Form Fields:**
   - Type Into: Email field
   - Type Into: Loan Amount field
   - Select Item: Loan Term dropdown
   - Type Into: Annual Income field
   - Type Into: Age field
3. **Submit:** Click Submit button
4. **Get Result:** 
   - Check for success message/loan ID
   - Check for error message
   - Set output arguments accordingly
5. **Close Browser**

---

## 4. UI Selectors & Elements

### 4.1 Input Fields Selectors
- **Email:** `<webctrl id='email' tag='INPUT' type='email' />`
- **Loan Amount:** `<webctrl id='amount' tag='INPUT' type='number' />`
- **Loan Term:** `<webctrl id='loanTerm' tag='SELECT' />`
- **Annual Income:** `<webctrl id='income' tag='INPUT' type='number' />`
- **Age:** `<webctrl id='age' tag='INPUT' type='number' />`

### 4.2 Button Selectors
- **Submit Button:** `<webctrl tag='BUTTON' aaname='Submit' type='submit' />`

### 4.3 Output Selectors
- **Success Message:** `<webctrl tag='DIV' class='alert alert-success' />`
- **Loan ID:** `<webctrl tag='SPAN' class='loan-id' />`
- **Error Message:** `<webctrl tag='DIV' class='alert alert-danger' />`

---

## 5. Data Structure

### 5.1 Config.xlsx (Settings Sheet)
| Key | Value | Description |
|-----|-------|-------------|
| UiBankURL | https://uibank.uipath.com/loans/apply | Target URL |
| BrowserType | Chrome | Browser to use |
| TimeoutMedium | 15000 | Medium timeout in ms |
| MaxRetries | 3 | Max retry attempts |
| ScreenshotPath | Exceptions_Screenshots | Screenshot folder |

### 5.2 TestData.xlsx Structure
| Column | Type | Example | Description |
|--------|------|---------|-------------|
| Email | String | john.doe@email.com | Applicant email |
| LoanAmount | Integer | 50000 | Loan amount in dollars |
| LoanTerm | Integer | 60 | Loan term in months |
| AnnualIncome | Integer | 85000 | Annual income |
| Age | Integer | 35 | Applicant age |
| Status | String | (empty) | Bot updates: SUCCESS/FAILED |
| LoanID | String | (empty) | Bot updates: Application ID |
| Remarks | String | (empty) | Bot updates: Error messages |

---

## 6. Exception Management & Logging

### 6.1 Exception Handling Strategy
- **System Exception:** Technical failures (browser crash, network timeout, element not found)
  - Action: Log error, take screenshot, close browser, retry transaction
  - Max retries: 3
  - If all retries fail: Mark as FAILED with "System Exception" remark

- **Business Exception:** Application rejected by UIBank business rules
  - Action: Log rejection reason, mark as REJECTED
  - No retry (not transient)

### 6.2 Logging Strategy
- **Log Level Info:** Transaction start/end, successful submissions
- **Log Level Warn:** Business exceptions, validation failures
- **Log Level Error:** System exceptions, technical failures
- **Log Level Fatal:** Critical failures requiring manual intervention

- **Log Fields:** Timestamp, Transaction Number, Email, Status, Error Message

---

## 7. Version Control & Deployment

### 7.1 Git Repository
- **URL:** https://github.com/abhisnow80/ClaudeDemo.git
- **Branch:** main
- **Structure:**
  ```
  ClaudeDemo/
  ├── Main.xaml
  ├── LoanApplicationProcess.xaml
  ├── Config.xlsx
  ├── TestData.xlsx
  ├── project.json
  ├── docs/
  │   ├── PDD_UIBank_Loan_Application.md
  │   └── SDD_UIBank_Loan_Application.md
  └── tic-tac-toe/
  ```

### 7.2 Deployment Steps
1. Clone repository on Windows machine
2. Open ClaudeDemo.uiproj in UiPath Studio
3. Restore dependencies (automatic)
4. Update Config.xlsx with environment-specific settings
5. Update TestData.xlsx with actual loan data
6. Run Main.xaml in Debug mode for testing
7. Publish to Orchestrator (optional)

---

## 8. Testing Strategy

### 8.1 Unit Testing
- Test each selector individually
- Verify data reading from Excel
- Test error handling paths

### 8.2 Integration Testing
- End-to-end test with 1 record
- Test with valid and invalid data
- Test retry logic
- Verify Excel output updates

### 8.3 User Acceptance Testing
- Process 10+ loan applications
- Verify success rate >95%
- Validate logging accuracy
- Check screenshot capture on errors

---

## 9. Performance Considerations

- **Average execution time:** 45-60 seconds per application
- **Browser startup:** 5-10 seconds
- **Form fill time:** 20-30 seconds
- **Submission/verification:** 10-15 seconds
- **Browser cleanup:** 5 seconds

**Optimization opportunities:**
- Keep browser open across transactions (reduces startup overhead)
- Parallel processing (if website supports)
- Reduce explicit waits with smart wait strategies

---

## 10. Maintenance & Support

### 10.1 Common Issues
| Issue | Cause | Resolution |
|-------|-------|------------|
| Element not found | Selector changed | Update selector in UiPath Studio |
| Timeout | Slow network | Increase timeout in Config.xlsx |
| Browser crash | Memory issue | Add browser restart logic |
| Data format error | Invalid test data | Validate data before processing |

### 10.2 Support Contacts
- **RPA Developer:** rpa-team@company.com
- **Business Owner:** loan-ops@company.com
- **IT Support:** it-support@company.com

---

## 11. Revision History

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | 2026-08-22 | RPA Team | Initial SDD creation |

---

**Document Status:** Approved  
**Approved By:** RPA Lead  
**Approval Date:** 2026-08-22
