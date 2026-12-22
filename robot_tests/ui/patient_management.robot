*** Settings ***
Library    SeleniumLibrary


*** Variables ***
${BASE_URL}              https://your-application-url.com

# Patient page locators
${ADD_PATIENT_BUTTON}    id=add-patient
${NAME_FIELD}            id=patient-name
${DOB_FIELD}             id=patient-dob
${PHONE_FIELD}           id=patient-phone
${SAVE_BUTTON}           id=save-patient
${SEARCH_FIELD}          id=patient-search


*** Keywords ***

Open Patient Application
    Open Browser    ${BASE_URL}    Chrome
    Maximize Browser Window

Create Patient
    [Arguments]    ${name}    ${dob}    ${phone}

    # Click Add Patient
    Wait Until Element Is Visible    ${ADD_PATIENT_BUTTON}    10s
    Click Element    ${ADD_PATIENT_BUTTON}

    # Enter patient details
    Wait Until Element Is Visible    ${NAME_FIELD}    10s
    Input Text    ${NAME_FIELD}    ${name}
    Input Text    ${DOB_FIELD}    ${dob}
    Input Text    ${PHONE_FIELD}    ${phone}

    # Save patient details
    Click Element    ${SAVE_BUTTON}

Search Patient
    [Arguments]    ${name}

    # Search for the created patient
    Wait Until Element Is Visible    ${SEARCH_FIELD}    10s
    Input Text    ${SEARCH_FIELD}    ${name}

    # Wait for patient to appear in the table
    Wait Until Element Is Visible
    ...    xpath=//tr[.//*[normalize-space()='${name}']]
    ...    10s

Verify Patient Details
    [Arguments]    ${name}    ${dob}    ${phone}

    # Locate the patient row
    ${patient_row}=    Set Variable
    ...    xpath=//tr[.//*[normalize-space()='${name}']]

    # Verify patient information
    Element Should Contain    ${patient_row}    ${name}
    Element Should Contain    ${patient_row}    ${dob}
    Element Should Contain    ${patient_row}    ${phone}

    Log To Console    Patient details verified successfully