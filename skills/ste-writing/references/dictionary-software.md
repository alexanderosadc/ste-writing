# Software engineering dictionary

Use this dictionary for text about software, infrastructure, or data. Keep
the technical terms your readers need. Use the meaning column to explain
a new term in B1 English. A dash in the last column means that this list
gives no source for that term.

- **TN**: a technical noun. Use it only as a noun, and only with this meaning.
- **TV**: a technical verb. Use it only as a verb, and only with this meaning.
- **avoid**: do not use this word or phrase. Write the word in "Use instead".
- **ISO source**: the standard in the IEEE SEVOCAB database
  (https://pascal.computer.org/sev_display/index.action) whose meaning agrees
  with the meaning here. The wording in this file is not copied from it.

Every word in this file has one type. If a word is a TN here, do not use it as
a verb. If the project glossary gives a different name for the same thing, use
the glossary name.

This file is a project list. It is not the ASD-STE100 dictionary, and ASD has
not approved it.

The checker loads this file with `--domain software`. It does not flag a TN or
a TV, and it reports each "avoid" word with its replacement.

| Word | Type | Meaning | Use instead | Example | ISO source |
|---|---|---|---|---|---|
| API | TN | A set of operations that a program makes available to other programs | — | "The API returns the order status." | ISO/IEC 19770-2:2015 |
| endpoint | TN | One address of an API that accepts requests | — | "Send the request to the orders endpoint." | — |
| request | TN | A message that a client sends to a server | — | "The client sends a request." | ISO/IEC/IEEE 24765l:2024 |
| response | TN | The message that a server sends back to a client | — | "The response contains the order ID." | — |
| client | TN | A program that sends requests to a server | — | "The client retries the request." | ISO/IEC/IEEE 24765l:2024 |
| server | TN | A computer or program that answers requests | — | "Start the server again." | ISO/IEC/IEEE 24765:2017 |
| service | TN | A program that runs all the time and does one job | — | "The payment service stopped." | — |
| module | TN | A part of a program that does a specific job | — | "The search module finds books by title." | — |
| microservice | TN | A small service that a team can deploy on its own | — | "The team updated only the search microservice." | — |
| workflow | TN | A set of steps and rules for a task | — | "The review workflow starts when a writer sends a draft." | — |
| edge server | TN | A server near the users or devices that it serves | — | "The edge server stores local copies of images." | — |
| frontend | TN | The part of an app that users see and use | — | "The frontend shows a list of books." | — |
| backend | TN | The part of an app that runs on a server and handles requests | — | "The backend saves the new address." | — |
| database | TN | A program that stores data in an organized form | — | "The database contains the orders." | ISO/IEC/IEEE 24765:2017 |
| schema | TN | The rules that set the structure of the data | — | "Update the schema before you deploy." | — |
| query | TN | A request to read or change data in a database | — | "The query takes 3 seconds." | — |
| transaction | TN | A set of database changes that succeed or fail together | — | "The transaction failed, so no data changed." | — |
| index | TN | A data structure that makes a database search faster | — | "Add an index on the email column." | — |
| primary key | TN | A field or group of fields that gives each row in a table a unique ID | — | "The books table uses the book ID as its primary key." | — |
| foreign key | TN | A field or group of fields that links a row to a key in the same or another table | — | "The foreign key links each order to a customer." | — |
| snapshot | TN | A record of the state of data at one point in time | — | "The server takes a snapshot at noon." | — |
| synchronization | TN | The process that keeps copies of data up to date with each other | — | "File synchronization starts when the laptop connects to the network." | — |
| timestamp | TN | A value that gives the date and time of an event | — | "Each record has a timestamp." | — |
| cache | TN | A fast store that keeps a copy of data for a short time | — | "The cache keeps the result for 60 seconds." | ISO/IEC/IEEE 24765c:2014 |
| queue | TN | A list of messages that a service reads in order | — | "Put the job in the queue." | ISO/IEC/IEEE 24765:2017 |
| message | TN | One unit of data that one program sends to another | — | "The worker reads one message at a time." | ISO/IEC/IEEE 31320-2:2012 |
| message broker | TN | A program that receives messages and sends them to other programs | — | "The message broker sends each request to a worker." | — |
| dead letter queue | TN | A queue for messages that a system cannot deliver or process | — | "The worker moves the message to the dead letter queue after three failed attempts." | — |
| payload | TN | The main data that a message carries | — | "The payload contains the order number." | — |
| publisher | TN | A program that sends messages to a topic or a message broker | — | "The publisher sends a message for each new order." | — |
| consumer | TN | A program that receives and processes messages | — | "The consumer reads the next message from the queue." | — |
| correlation ID | TN | A value that links messages about the same task | — | "Use the same correlation ID for the request and the response." | — |
| event | TN | A change of state in a system that a program can detect or send | — | "The service sends an event when a payment completes." | ISO/IEC TR 7052:2023 |
| webhook | TN | A request that a system sends to a URL when an event occurs | — | "The webhook sends the payment status." | — |
| log | TN | A file or stream that a program writes its records to | — | "Write the error to the log." | — |
| metric | TN | A defined method to measure an attribute, with its measurement scale | — | "The team defines a metric for response time." | ISO/IEC 14102:2008 |
| measured value | TN | The number that one measurement of a metric gives | — | "The measured value of the CPU metric is 95%." | — |
| alert | TN | A message that tells an operator about a problem | — | "Send an alert to the on-call engineer." | — |
| incident | TN | An unplanned problem that stops or slows a service | — | "The team closed the incident at 14:00." | ISO/IEC 29110-5-1-2:2025 |
| deployment | TN | The act or result of putting a release on servers | — | "The deployment failed." | IEEE 2675-2021 |
| release | TN | A version of the software that the team makes available | — | "Release 2.3 adds the export feature." | ISO/IEC 19770-5:2015 |
| version number | TN | The number that identifies a release | — | "Increase the version number." | — |
| build job | TN | The automated task that builds the software | — | "The build job failed." | — |
| pipeline | TN | A design technique: the output of one process is the input of the next process | — | "The parser and the validator form a pipeline." | IEEE 2675-2021 |
| development pipeline | TN | A set of tools that builds, tests, and deploys a package in a controlled way | — | "The development pipeline runs each time a developer commits code." | ISO/IEC TR 7052:2023 |
| repository | TN | The store that keeps the code and its history | — | "Clone the repository." | IEEE 828-2012 |
| branch | TN | A point in a program where the program selects one of two or more sets of statements to run | — | "Add a test case for each branch." | ISO/IEC/IEEE 24765:2017 |
| repository branch | TN | A separate line of changes in a repository | — | "Create a repository branch for the fix." | — |
| pull request | TN | A request to merge one repository branch into another | — | "Open a pull request." | — |
| container | TN | A running copy of a container image | — | "The container stopped." | — |
| container image | TN | A file that contains a program and everything that it needs to run | — | "Build the container image." | — |
| cluster | TN | A group of servers that work as one system | — | "The cluster has 5 nodes." | — |
| node | TN | One computer in a network or a cluster that processes, stores, and sends data | — | "Remove the node from the cluster." | ISO/IEC 10746-3:2009 |
| load balancer | TN | A server that sends requests to several other servers | — | "The load balancer sends traffic to 3 servers." | — |
| rate limit | TN | The maximum number of requests that a client can send in a time period | — | "The rate limit is 100 requests each minute." | — |
| timeout | TN | The maximum time that a program waits for a response | — | "Set the timeout to 30 seconds." | — |
| retry | TN | One more attempt after an attempt failed | — | "The client makes 3 retries." | — |
| heartbeat | TN | A message that a program sends at regular times to show that it still runs | — | "The worker sends a heartbeat every 30 seconds." | — |
| health check | TN | A check that shows if a service works as expected | — | "The health check failed because the service could not reach the database." | — |
| fallback | TN | A second option that a system uses when the first option fails | — | "If the network fails, the app uses a local copy as a fallback." | — |
| exponential backoff | TN | A rule that multiplies the wait time by a fixed number greater than one after each failure | — | "With exponential backoff, the client waits 1 second, then 2 seconds, then 4 seconds." | — |
| rollback | TN | The return of a system to an earlier release | — | "The team did a rollback to release 2.2." | — |
| database migration | TN | A change to the schema or data of a database | — | "Run the database migration before the deployment." | — |
| backup | TN | A copy of data that you can use to restore it | — | "Make a backup before the database migration." | ISO/IEC/IEEE 24765:2017 |
| access token | TN | A string that a client sends to show that it has access | — | "The access token expires after 1 hour." | — |
| access control | TN | Rules and checks that decide who can use a resource and what they can do | — | "The app uses access control to limit who can edit a report." | — |
| audit log | TN | A record of who did what and when | — | "The audit log shows who changed the price." | — |
| session | TN | A period when a system keeps track of one user's activity | — | "The session ends when the user signs out." | — |
| session token | TN | A value that lets a server match a request to a session | — | "The browser sends the session token with each request." | — |
| credential | TN | A secret that a user or program uses to sign in | — | "Store each credential in the vault." | — |
| secret | TN | A value that only authorized programs or people can read | — | "Do not write a secret in the log." | — |
| permission | TN | The right to do one action on one resource | — | "The access role gives read permission." | ISO/IEC 10746-2:2009 |
| role | TN | A function that a project team member does, such as testing or coding | — | "The tester role writes the test cases." | PMBOK Guide |
| access role | TN | A set of permissions that you give to users | — | "Give the admin access role to the operator." | — |
| configuration | TN | The settings that control how a program operates | — | "Change the configuration." | ISO/IEC/IEEE 24765:2017 |
| configuration file | TN | A file that holds settings for a program | — | "The configuration file sets the port number." | — |
| environment variable | TN | A named value that a program can read from its environment | — | "The app reads the folder name from an environment variable." | — |
| environment | TN | The conditions and influences around a system that have an effect on it | — | "The system operates in an environment with no network access." | ISO/IEC/IEEE 12207:2026 |
| test environment | TN | The facilities, hardware, software, and procedures that you need to run a test | — | "Test the change in the test environment." | ISO/IEC/IEEE 29119-2:2021 |
| production environment | TN | The servers and settings that real users use | — | "Deploy to the production environment on Monday." | — |
| feature flag | TN | A setting that turns a feature on or off without a deployment | — | "Turn off the feature flag." | — |
| dependency | TN | A library or service that a program needs | — | "Update the dependency to version 4." | — |
| library | TN | Code that other programs use | — | "The library parses dates." | — |
| package | TN | A file that contains a library or program for installation | — | "Install the package." | — |
| test case | TN | One test with its inputs and its expected result | — | "The test case failed." | ISO/IEC/IEEE 29119-2:2021 |
| test suite | TN | A set of test cases | — | "Run the test suite." | ISO/IEC/IEEE 29119-1:2022 |
| unit test | TN | A check of one small part of a program on its own | — | "The unit test checks how the function rounds a price." | — |
| integration test | TN | A check of how two or more parts of a system work together | — | "The integration test checks that the service can read from the database." | — |
| regression test | TN | A check that a change did not break a feature that worked before | — | "Run the regression test after you change the search module." | — |
| acceptance criteria | TN | The conditions that a change must meet before the team can accept it | — | "The team checks the export against the acceptance criteria." | — |
| flaky test | TN | A test case that passes and fails on the same code | — | "Fix the flaky test." | — |
| edge case | TN | An input or state at the limit of what a program accepts | — | "Add a test case for each edge case." | — |
| stack trace | TN | The list of functions that were active when an error occurred | — | "The stack trace shows the failed function." | — |
| error message | TN | The text that a program shows when an operation fails | — | "The error message gives the file name." | ISO/IEC/IEEE 24765l:2024 |
| idempotency key | TN | A value that stops a server from doing one request two times | — | "Send an idempotency key with each payment." | — |
| first-class function | TN | A function that a program can store and pass as a value | — | "Python has first-class functions." | — |
| first-class citizen | TN | A value type that a language lets you store, pass, and return | — | "Functions are first-class citizens in Python." | — |
| robust regression | TN | A regression method that outliers do not change much | — | "Use robust regression for the sensor data." | — |
| robust statistics | TN | Statistics that outliers do not change much | — | "The report uses robust statistics." | — |
| leverage ratio | TN | A financial ratio of debt to equity | — | "The leverage ratio is 2.5." | — |
| grace period | TN | The time after a deadline when the system still accepts an action | — | "The subscription has a grace period of 7 days." | — |
| deploy | TV | To put a release on servers | — | "Deploy release 2.3." | — |
| install | TV | To put a program or package on a computer so that it can run | — | "Install the package." | — |
| configure | TV | To set the settings of a program | — | "Configure the timeout." | — |
| parse | TV | To read text and identify its parts with a set of rules | — | "The app parses the date into a day, a month, and a year." | — |
| synchronize | TV | To update copies of data so that they match | — | "Synchronize the files on both devices." | — |
| subscribe | TV | To ask a system to send new messages about a topic | — | "Subscribe to updates about new orders." | — |
| restart | TV | To make a program continue after a failure, from the data that it recorded at a checkpoint | — | "Restart the job from the last checkpoint." | ISO/IEC/IEEE 24765:2017 |
| build | TV | To make runnable software from source code | — | "Build the project." | ISO/IEC TR 18018:2010 |
| merge | TV | To join the changes of one repository branch into another repository branch | — | "Merge the repository branch into main." | ISO/IEC/IEEE 24765:2017 |
| revert | TV | To return code or a system to an earlier state | — | "Revert the deployment to release 2.2." | — |
| test | TV | To run test cases on software | — | "Test the change in the test environment." | ISO/IEC 25051:2014 |
| authenticate | TV | To make sure that a user or program is who it says it is | — | "The server authenticates each request." | — |
| authorize | TV | To give or check permission for an action | — | "The service authorizes the request." | — |
| encrypt | TV | To change data into a form that only a key can read | — | "Encrypt the backup." | — |
| decrypt | TV | To change encrypted data back into a readable form | — | "Decrypt the file with the key." | — |
| publish | TV | To make a release or a package available to users | — | "Publish the package." | — |
| commit | TV | To add the changes in your working copy to a repository branch | — | "Commit the change." | ISO/IEC/IEEE 24765:2017 |
| deprecate | TV | To mark a feature as one that a later release removes | — | "Deprecate the old endpoint." | — |
| the deploy | avoid | — | the deployment | "The deployment failed." | — |
| the install | avoid | — | the installation | "The installation takes 2 minutes." | — |
| the build failed | avoid | — | the build job failed | "The build job failed." | — |
| the test failed | avoid | — | the test case failed | "The test case failed." | — |
| cache the | avoid | — | keep ... in the cache | "Keep the result in the cache." | — |
| log the | avoid | — | write ... to the log | "Write the error to the log." | — |
| queue the | avoid | — | put ... in the queue | "Put the job in the queue." | — |
| alert the | avoid | — | send an alert to | "Send an alert to the team." | — |
| email the | avoid | — | send ... by email | "Send the report by email." | — |
| ping the | avoid | — | contact | "Contact the team." | — |
| prod | avoid | — | production environment | "Deploy to the production environment." | — |
| repo | avoid | — | repository | "Clone the repository." | — |
| config | avoid | — | configuration | "Change the configuration." | — |
| env | avoid | — | test environment, or production environment | "Use the test environment." | — |
| infra | avoid | — | infrastructure | "The infrastructure team owns the cluster." | — |
| db query | avoid | — | database query | "The database query returns three rows." | — |
| db migration | avoid | — | database migration | "Run the database migration once." | — |
| async request | avoid | — | asynchronous request | "The app sends an asynchronous request so you can use the app while it waits." | — |
| bump the version | avoid | — | increase the version number | "Increase the version number." | — |
| blast radius | avoid | — | the parts of the system that a change affects | — | — |
| happy path | avoid | — | the normal flow | — | — |
| under the hood | avoid | — | internally | — | — |
| out of the box | avoid | — | by default | — | — |
| lgtm | avoid | — | I approve this change | — | — |
| wip | avoid | — | work in progress | — | — |
