*** Settings ***
Documentation     End-to-End API Automation Demo (Offline Local Mock Server)
Library           RequestsLibrary
Library           Collections
Library           robot_tests.api.mock_server.MockServer

Suite Setup       Setup Local API Environment
Suite Teardown    Teardown Local API Environment

*** Variables ***
${BASE_URL}       http://127.0.0.1:8765
${SESSION_NAME}   local_api
${CREATED_POST_ID}    ${None}

*** Test Cases ***
TC01 Verify GET User Details And Response Time
    [Tags]             smoke    get
    ${response}=       GET On Session    ${SESSION_NAME}    /users/1    timeout=10
    Status Should Be   200               ${response}
    ${elapsed}=        Set Variable      ${response.elapsed.total_seconds()}
    Should Be True     ${elapsed} < 2.0
    ${body}=           Set Variable      ${response.json()}
    Should Be Equal As Strings           ${body}[username]    Bret
    Should Contain     ${body}[email]    @

TC02 Verify POST Create Resource And Chaining
    [Tags]             regression    post
    ${payload}=        Create Dictionary    title=Accenture QA Prep    userId=${1}
    ${post_resp}=      POST On Session      ${SESSION_NAME}    /posts    json=${payload}
    Status Should Be   201                  ${post_resp}
    ${created_id}=     Set Variable         ${post_resp.json()}[id]
    Set Suite Variable    ${CREATED_POST_ID}    ${created_id}
    Log                Created Resource ID: ${created_id}


TC03 Verify Polling With Wait Until Keyword Succeeds
    [Tags]             smoke    wait
    Wait Until Keyword Succeeds    15s    2s    Verify Post Status Is Ready    ${CREATED_POST_ID}

*** Keywords ***
Setup Local API Environment
    Start Mock Server    8765
    Create Session       ${SESSION_NAME}    ${BASE_URL}    timeout=10

Teardown Local API Environment
    Delete All Sessions
    Stop Mock Server

Verify Post Status Is Ready
    [Arguments]       ${post_id}
    ${resp}=          GET On Session    ${SESSION_NAME}    /posts/${post_id}
    Status Should Be  200               ${resp}
    Dictionary Should Contain Key       ${resp.json()}     title

