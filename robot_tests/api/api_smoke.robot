*** Settings ***
Library    RequestsLibrary
Library    Collections

*** Variables ***
${BASE_URL}    https://www.actitime.com


*** Test Cases ***
Verify GET User API And Status Code
    [Tags]    smoke    api
    Create Session    jsonplaceholder    ${BASE_URL}    verify=${True}
    ${response}=      GET On Session     jsonplaceholder    /free-online-trial
    Status Should Be  200                ${response}
#    ${json_body}=     Set Variable       ${response.json()}
#    Should Be Equal As Strings           ${json_body}[username]    Bret
#    Log               Fetched User Email: ${json_body}[email]
