@@ getting-started | Start here | First setup, step by step | From a new SmartVoIP-PBX to your first call.
You need a computer on the same office network as the PBX. Do the steps in this order, because each one uses the one before it.

1. **Open the web page of the PBX.** In a browser, enter `https://` and the PBX address, for example `https://192.168.1.10`. The browser warns about the certificate because the PBX made it itself. On your own office network you can continue.
2. **Sign in and change the password.** Use the login from your installer. The PBX asks for a new password straight away.
3. **Set the time.** Open [Date and time](help:time-settings) and choose `Asia/Karachi`. Office hours and call reports depend on it.
4. **Add your staff.** Create an [extension](help:extensions) for each person.
5. **Connect the phones.** See [Connect a phone](help:phones). Call from one extension to another to test.
6. **Add your phone line.** Create a [telephony provider](help:providers).
7. **Allow outgoing calls.** Add an [outgoing route](help:outbound-routes).
8. **Decide who answers.** Add an [incoming route](help:incoming-routes), then a [voice menu](help:ivr-menu) or a [queue](help:call-queues) if you want one.
9. **Set office hours.** Use [Off-work times](help:off-work-times).
10. **Protect the system.** Go through the [security checklist](help:security-checklist).

> Change or remove the sample staff, queues and menu when your own are working. The sample greeting is in English, and an Urdu one is under [Sound files](help:sound-files).

@@ phones | Start here | Connect a phone | Desk phones, computers and mobiles.
Any phone or app that supports SIP can be an extension.

## What to enter in the phone

| Setting | Value |
|---|---|
| Server, domain or registrar | Address of the PBX, for example `192.168.1.10` |
| Port | `5060` |
| User name and authentication name | The extension number, for example `201` |
| Password | **Password for SIP** from the employee's page |
| Transport | UDP or TCP |

On the employee's page, **SIP client connection parameters** shows these values, ready to copy.

## Encrypted calls

Choose TLS in the phone and use port `5061`. Add `-TLS` to the user name, for example `201-TLS`, and keep the same password.

## Ordinary (analogue) phones

Connect them through an ATA adapter. Enter the same values in the adapter, one extension for each phone socket.

## Phones outside the office

Connect through a VPN to the office network. It keeps the PBX off the public internet, where it would be attacked within hours.

## The phone doesn't connect

- Check the extension number and SIP password for typing mistakes.
- Check that the phone and the PBX can reach each other on the network.
- After several wrong passwords the PBX blocks the phone's address. See [Intrusion protection](help:fail2-ban).

@@ calling | Start here | Using your phone | Transfer, park and pick up calls.
These keys work on every phone. Your administrator can change them in [General settings](help:general-settings).

| To do this | Press |
|---|---|
| Transfer a call after speaking to your colleague | `##`, then the extension. Speak, then hang up |
| Transfer a call straight away | `**`, then the extension |
| Park a call | Transfer it to `800`. You hear a number such as `801` |
| Collect a parked call from any phone | Dial the number you heard, `801` to `820` |
| Answer a colleague's ringing phone | `*8` and the extension, for example `*8201` |

If nobody answers a transfer with `##`, the call comes back to you.

## A secretary calls for the boss

The boss is extension 202 in this example.

1. The secretary dials the customer and asks him to hold.
2. She presses `##202`. The customer hears music, and the boss's phone rings.
3. She tells the boss who is on the line.
4. She hangs up. The boss and the customer are connected.

If the boss doesn't want the call, he hangs up and the customer is back with the secretary. To hand the call over without speaking first, she presses `**202`. The **Transfer** key of a desk phone does the same as `##`.

> **Emergency calls:** internet phones don't work during a power cut or when the network is down. Keep a charged mobile in the office for 1122 and 15.

@@ security-checklist | Start here | Security checklist | Ten minutes that can save a large phone bill.
Attackers look for phone systems to make expensive international calls on someone else's account. These steps stop most of them.

1. **Keep the PBX off the internet.** Don't forward ports `80`, `443`, `22` or `5060` from your router to it. Use a VPN for remote staff and support.
2. **Use a long admin password** that you don't use anywhere else.
3. **Keep the generated SIP passwords.** Never use the extension number as its password.
4. **Turn on the firewall** and allow only your own networks. See [Network firewall](help:firewall).
5. **Turn on intrusion protection.** See [Intrusion protection](help:fail2-ban).
6. **Allow only the numbers you call.** Don't create an outgoing route for `00` unless you need international calls.
7. **Ask your phone line provider for a daily spending limit.**
8. **Keep "Allow incoming calls from any servers" off** in [General settings](help:general-settings).
9. **Look at the call history once a week** for calls at night or to countries you don't deal with.
10. **Delete the extensions of people who leave.**

@@ troubleshooting | Start here | Solve a problem | The most common problems and what to check.
## Nobody can call out

- Open [Telephony providers](help:providers) and check that the provider is connected.
- Check that an [outgoing route](help:outbound-routes) matches the number you dialled.
- Ask the provider whether the account has credit.

## Callers can't reach you

- Check the provider's status, then the [incoming route](help:incoming-routes) for that provider.
- Check whether an [off-work time](help:off-work-times) rule applies now, and that the [date and time](help:time-settings) are right.

## One side can't hear the other

This is nearly always a network problem. Check that the firewall or router between the phone and the PBX passes UDP ports `10000` to `10800`. If the PBX is behind a router, fill in the router part of [Network interfaces](help:network).

## A phone suddenly stops working

Its address may be blocked after wrong passwords. Look under **Blocked addresses** in [Intrusion protection](help:fail2-ban).

## Before you call support

Write down the time of the call, the number that called and the number that was called. You can collect the logs in [System logs](help:system-diagnostic).

@@ ai-assistant | Start here | AI assistant | Ask Claude or another AI assistant about your phone system.
SmartVoIP AI Assistant connects an AI assistant to SmartVoIP-PBX. You can ask:

- "Who called yesterday and didn't get through?"
- "Which phones are offline?"
- "What happens to a call that comes in on Sunday evening?"

It can only read until you allow changes.

## What you need

- An office PC that can open the PBX web page. Don't install the assistant on the PBX itself.
- Claude Desktop, or another AI program that supports MCP.
- The installer file from us.

## Set it up

1. In the PBX, open [API keys](help:api-keys) and add a key. Leave **Full access permissions** off, and give it "Read" on the parts you want to ask about.
2. Open the installer file in Claude Desktop.
3. Enter the PBX address and the key.
4. Ask: "Check the PBX connection."

> **Privacy:** what the assistant reads, such as names, phone numbers and call records, is sent to the AI service. Tell your staff, and check that this suits your company's rules.

@@ connect-offices | Start here | Connect two offices | Dial between branches by extension number.
You need a SmartVoIP-PBX in each office and a VPN between the two networks. Each office needs its own number range, for example `201` to `299` in Sialkot and `301` to `399` in Lahore.

In **each** office:

1. Open [Telephony providers](help:providers) and choose **Connect SIP**.
2. As **Account type**, choose the one without registration. As **Provider server address**, enter the VPN address of the *other* PBX.
3. In **Network filter**, allow only the other office's network.
4. Add an [outgoing route](help:outbound-routes) for the other office's numbers. In Sialkot: number begins with `3`, and the rest of the number has `2` digits.
5. Add an [incoming route](help:incoming-routes) for calls from the other office.

Test in both directions. For three or more offices, ask us to plan the numbers first. See [SmartVoIP-Connect](page:products/connect).

@@ extensions | Telephony | Extensions | Add staff and give each one a phone number.
Each person who uses the phone system is an *employee* with an extension number.

![extensions-modify](The page for a new employee)

## Add an employee

1. Open **Telephony → Extensions** and click **Add new employee**.
2. Enter the name. The PBX suggests the next free number.
3. Add the mobile number and email address if you want calls and messages to reach them there. Write the mobile number as you dial it, for example `03001234567`.
4. Keep the generated **Password for SIP**.
5. Click **Save**, then [connect the phone](help:phones).

## Forward calls when someone doesn't answer

On the **Routing settings** tab you can choose where a call goes when the phone:

- isn't answered within the seconds you set
- is busy
- is switched off or disconnected

## Useful advanced settings

| Setting | What it does |
|---|---|
| Record all employee calls | Saves this person's calls in the [call history](help:call-detail-records) |
| Accept multiple simultaneous calls | On: a second call rings while they talk. Off: the second caller is treated as "busy" |
| Network filter | Lets the phone connect only from the network you choose |

## Add many people at once

Use the arrow beside **Add new employee** to import a CSV file. Download the template there first.

@@ smart-dashboard | Telephony | Dashboard | See every call, and listen, join, take over or disconnect.
The dashboard belongs to the [Call control](help:call-control) module. Open **Telephony → Dashboard**. The calls are updated every two seconds.

![smart-dashboard](Two calls that are going on, and the state of phones and lines)

The top row shows the calls now, connected phones, working lines and today's calls. Below the calls you see whether each phone is free, ringing or in a call, and how busy the server is.

## Allow someone to listen and join

1. Open **Modules → Call control → Settings** and turn on **Supervisors may listen to calls**.
2. On the **Listening** tab, add the supervisor's extension. Turn on **May also speak to the extension, join its calls and take them over** if he may do that.
3. On the dashboard, choose this extension under **My phone**.

## Use the buttons

Your own phone rings when you click one of the first four buttons. Pick it up and you are connected.

| Button | What happens |
|---|---|
| Listen | You hear both people. They don't hear you |
| Whisper | Your employee hears you, the customer doesn't |
| Join | All three of you hear each other |
| Take over | You talk to the customer, and the employee is disconnected |
| Disconnect | Ends the call. Click twice, so that it doesn't happen by mistake |

Every use is written to the **Log** tab of Call control.

> Everyone who can sign in to the web page of the PBX can use these buttons. Tell your staff that calls may be listened to, and your callers where the law asks for it.

@@ call-queues | Telephony | Call queues | Let callers wait for the next free person.
A queue has its own number. Calls to it ring the people you choose, and callers hear music while they wait.

![call-queues-modify](Settings of a call queue)

## Create a queue

1. Open **Telephony → Call queues** and click **Create new queue**.
2. Enter a name, such as "Sales".
3. Add the employees who answer.
4. Choose how calls are shared out.
5. Choose where callers go if nobody answers, then click **Save**.

## Ways to share out calls

| Strategy | Who rings |
|---|---|
| All simultaneously | Everyone at once |
| Sequentially round-robin | The next person after the one who took the last call |
| Least busy (by time) | Whoever has waited longest since their last call |
| Least busy (by load) | Whoever has taken the fewest calls |
| Linear | Each person in order, from the top of the list |
| Linear with accumulation | In order, and the earlier phones keep ringing |
| Random | Any free person |

## Don't leave callers waiting for ever

Always fill in the call routing for failures: a long wait, or no agents in the queue. Send those calls to a manager or another number.

@@ ivr-menu | Telephony | IVR menu | "Press 1 for sales, 2 for support."
A voice menu plays a greeting and sends the caller to the number for the key they press.

![ivr-menu-modify](Settings of a voice menu)

1. First add your greeting in [Sound files](help:sound-files).
2. Open **Telephony → IVR menu** and click **Create new IVR menu**.
3. Enter a name and choose the greeting.
4. Under **Actions on extension dialing**, enter a digit and choose where it goes: a person, a [queue](help:call-queues) or another menu.
5. Set the **Default number** for callers who press nothing.
6. Click **Save**, then send calls to the menu with an [incoming route](help:incoming-routes).

**Allow dialing any internal extension** lets callers dial a person directly if they know the number.

> Keep the greeting short, and offer no more than four or five choices.

@@ conference-rooms | Telephony | Conferences | Several people on one call.
1. Open **Telephony → Conferences** and click **Add conference**.
2. Enter a name and a number.
3. Set a PIN code, so only invited people can join.
4. Click **Save**.

Staff join by dialling the conference number. To let outside callers join, send an [incoming route](help:incoming-routes) or a [voice menu](help:ivr-menu) key to it. In that case, always set a PIN.

@@ sound-files | Telephony | Sound files | Greetings, announcements and music on hold.
**Audio files** are used in voice menus, queues and off-work rules. **Music on hold** is what callers hear while they wait.

1. Open **Telephony → Sound files** and choose the tab.
2. Click **Add new sound file**.
3. Upload a file, or choose **Record using microphone**.
4. Enter a clear name, such as "Main greeting 2027", and click **Save**.

Use only music that you have the right to play in public.

@@ call-detail-records | Telephony | Call history | Find calls and listen to recordings.
Open **Telephony → Call history**. Each line shows the date, who called, who was called and how long it lasted.

- **Choose the dates** at the top of the page.
- **Search** by phone number. You can search the caller, the person called or the line number.
- **Play or download** a recording from the line of the call.

Recording is switched on for each [employee](help:extensions) and in [General settings](help:general-settings). How long recordings are kept is set in [Storage](help:storage).

> **Before you record:** tell callers and staff that calls are recorded. In General settings you can choose a message that plays before the call.

@@ providers | Routing | Telephony providers | Connect your phone lines.
A provider is the connection to the outside world: an internet phone line (SIP trunk), a gateway for landlines, or another PBX.

![providers-modifysip](Settings of a SIP provider)

## Add an internet phone line

1. Open **Routing → Telephony providers** and click **Connect SIP**.
2. Enter a name.
3. Choose the **Account type**. Use *Outgoing registration* when your provider gave you a login and password.
4. Enter the server address, login and password from the provider.
5. Click **Save**. The status turns green when the line is connected.
6. Add an [outgoing route](help:outbound-routes) and an [incoming route](help:incoming-routes).

Leave the advanced settings as they are unless the provider tells you to change them.

## Connect PTCL and other landlines

Landlines need an FXO gateway, a small box with sockets for the lines. The gateway connects to the PBX as a SIP provider. See [Landlines with a Dinstar gateway](help:fxo-gateway), or let us supply it and set it up.

@@ fxo-gateway | Routing | Landlines with a Dinstar gateway | Connect PTCL lines through an FXO gateway.
These steps are for the Dinstar DAG gateways with FXO ports. The menu names may differ a little on other models and versions. Keep the gateway and the PBX in the same office network, and never open the gateway to the internet.

In this example the PBX is `192.168.1.10`, the gateway is `192.168.1.20` and the landline is `0524595511`. Use your own values.

## On the gateway

1. Connect the PTCL cable to an **FXO** port, not FXS, and the network cable to the network port.
2. Open the web page of the gateway. Its address and login are on its label or in its manual. Change the password.
3. Under **Network**, give it a fixed address.
4. Under **Call & Routing → IP Trunk**, add the PBX: address `192.168.1.10`, port `5060`. Turn on the heartbeat if it is offered.
5. Under **Port Group**, add the FXO ports of your landlines to one group.
6. Under **Tel → IP/Tel Routing**, send calls from this port group to the trunk of the PBX.
7. Under **IP → Tel Routing**, send calls from the trunk, with any prefix, to the port group.
8. In the settings of each FXO port, set **Offhook Auto-Dial** to the number of this landline, `0524595511`. Without it, callers hear a second dial tone.
9. Turn on caller ID detection for the FXO ports.
10. Allow the codecs G.711A and G.711U, save, and restart the gateway.

## On the PBX

1. Open **Routing → Telephony providers → Connect SIP**. Name it "PTCL gateway".
2. As **Account type**, choose the one without registration. Enter the address of the gateway, `192.168.1.20`, and port `5060`.
3. Add an [incoming route](help:incoming-routes): choose this provider, enter `0524595511` as **Additional number (DID)** and choose who answers.
4. Add an [outgoing route](help:outbound-routes) through this provider. With one gateway, "begins with `0`" covers mobiles and other cities. For local numbers without a code, add one for their first digit and length.
5. Under [Network firewall](help:firewall), the office network must be allowed.

## Test

- Call the landline from a mobile. The person you chose must ring, with the caller's number on the screen.
- Call a mobile from an extension.
- Let the caller hang up first, and check that the line is free again after a few seconds.

| Problem | What to check |
|---|---|
| Line stays busy after the caller hangs up | Busy tone detection of the FXO port. In Pakistan: 400 Hz, half a second on, half a second off |
| No caller number | Caller ID must be active at PTCL. Try detection before and after the ring |
| Echo or low sound | Run the impedance test of the FXO port, then change the gain in small steps |
| Nothing arrives at the PBX | Address and port of the trunk, and the firewall of the PBX |
| The call rings at the wrong place | The Offhook Auto-Dial number must be the same as in the incoming route |

@@ incoming-routes | Routing | Incoming routes | Decide who answers calls from outside.
![incoming-routes-index](The list of incoming routes)

## Add a rule

1. Open **Routing → Incoming routes** and click **Add new rule**.
2. Choose the **Provider** the call comes from, or any provider.
3. If you have several numbers on one line, enter the number that was dialled in **Additional number (DID)**.
4. Choose where the call goes: a person, a [queue](help:call-queues), a [voice menu](help:ivr-menu) or a conference.
5. Set how many seconds to wait before the next rule is tried, and click **Save**.

Rules are checked from top to bottom. Drag a rule to change the order.

**Default incoming route** at the bottom of the page handles every call that no rule matches. Send it to someone who is always there.

@@ outbound-routes | Routing | Outgoing routes | Choose which line each call uses.
An outgoing route compares the dialled number with a pattern and sends the call to a provider. Without a route, nobody can call out.

![outbound-routes-modify](Settings of an outgoing route)

## Examples for Pakistan

| Calls to | Number begins with | Digits in the rest |
|---|---|---|
| Mobiles, such as 0300 1234567 | `03` | `9` |
| Lahore, such as 042 12345678 | `042` | `8` |
| Sialkot, such as 052 1234567 | `052` | `7` |
| Rescue 1122 | `1122` | `0` |
| Police 15 | `15` | `0` |

Ask your provider whether emergency numbers work on your line, and test how your office reaches them.

Some providers want the number in the form `923001234567`. In **Transform number**, remove `1` digit from the start and add `92`.

Rules are checked from top to bottom. Add a second rule with another provider to have a spare line.

> Don't add a rule for numbers that begin with `00` unless you need international calls. See the [security checklist](help:security-checklist).

@@ off-work-times | Routing | Off-work times | What callers hear at night, on Sundays and on holidays.
![off-work-times-modify](Settings of an off-work time)

1. Open **Routing → Off-work times** and click **Add time interval**.
2. Choose the time: dates for a holiday, weekdays for a weekly holiday, or hours for the evening.
3. Choose what happens: play a [sound file](help:sound-files) or transfer the call, for example to a mobile.
4. Click **Save**.

You need more than one rule for a normal week. For an office open from 9 to 6, Monday to Saturday:

| Rule | Weekdays | Hours |
|---|---|---|
| Evening | Monday to Saturday | 18:00 to 23:59 |
| Early morning | Monday to Saturday | 00:00 to 08:59 |
| Sunday | Sunday | 00:00 to 23:59 |

To use a rule for only some of your lines, turn on **Apply only to specific incoming routes**.

@@ pbx-extension-modules | Modules | Installed modules | Add functions with modules from Smart IT Solutions.
Modules add functions to the PBX, such as [Call control](help:call-control) and the [Call centre](help:auto-dialer). Our modules need no licence key and no internet connection.

## Add or update a module

1. Make a [backup](help:backup).
2. Open **Modules → Installed modules** and click **Upload new module**.
3. Choose the zip file that you got from us.
4. Switch the module on.

An update is installed the same way. The settings of the module stay.

> Use only files from a source you trust, because a module has full control of the PBX. Ask us before adding one to a system we support.

@@ call-control | Modules | Call control | Block callers, route important callers, page the office and listen to calls.
Call control is a SmartVoIP module. If you don't see **Modules → Call control**, ask us for the file, then add it under **Modules → Installed modules → Upload new module** and switch it on. It needs no licence and no internet connection.

![call-control](Numbers that are blocked, and callers who go to a chosen person)

## Block a caller

1. Open **Modules → Call control** and click **Add a number**.
2. Enter the number. `0300 1234567`, `923001234567` and `+92 300 1234567` count as the same number.
3. Choose **Block** and click **Save**.

- Put `*` at the end to block every number with the same beginning, for example `0310*`.
- **Always let through** makes an exception for one number.
- **Recent callers** lists the last callers, with a **Block** button.
- **Block a list** takes many numbers at once.
- Under **Settings** you choose what a blocked caller hears, and whether to block callers who hide their number.

## Send a caller to a chosen person

Choose **Send to** instead of **Block**, then choose the extension, queue or menu. If nobody answers in the time you set, the call follows the normal [incoming route](help:incoming-routes). Turn on **Also outside working hours** for callers who may always reach you.

## Page the office

1. On the **Paging** tab, click **Add a group**.
2. Enter a name and a code, such as `*55`, and choose the phones.
3. Dial the code from any extension and speak after the beep.

Free phones answer by themselves on the loudspeaker. Phones that are in a call are left alone. A page ends after five minutes at the latest.

### Let the desk phones answer by themselves

The PBX marks a page with the text `Auto Answer`. Each phone must be told to answer such a call.

For **Polycom VVX** phones, such as the VVX 411, save this as `paging.cfg` and import it in the phone's web page under **Utilities → Import & Export Configuration**:

    <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
    <PHONE_CONFIG>
      <ALL voIpProt.SIP.alertInfo.1.value="Auto Answer"
           voIpProt.SIP.alertInfo.1.class="autoAnswer" />
    </PHONE_CONFIG>

Use `ringAutoAnswer` in place of `autoAnswer` if the phone should ring once first. Other brands have a setting called auto answer, intercom or paging.

Most mobile apps don't answer by themselves. They ring for 15 seconds, and you can answer to hear the announcement. Leave mobiles out of the group if that disturbs people.

## Listen to calls

Listening is off until you switch it on. With a mouse instead of codes, and to join or take over a call, use the [dashboard](help:smart-dashboard).

1. On the **Settings** tab, turn on **Supervisors may listen to calls**.
2. On the **Listening** tab, add a supervisor and choose whom he may listen to.
3. The supervisor dials `*56` and the extension, for example `*56201`.

The two people in the call hear nothing of it. If you also allow a supervisor to speak to the extension, he dials `*57201`. Then the employee hears him and the customer doesn't.

Every use, and every refused attempt, is written to the **Log** tab.

> Tell your staff that calls may be listened to, and your callers where the law asks for it. Ask your lawyer if you are not sure.

@@ auto-dialer | Modules | Call centre and auto dialer | Call a list of people and show your agents who is on the line.
The call centre module belongs to [SmartVoIP-CC](page:products/cc). It calls the people on your list, connects them to free agents and opens the customer in your CRM.

> Call only people who may be called. PTA's rules on unsolicited calls apply in Pakistan, with the Do Not Call Register. Find out before you start whether your company must register as a telemarketer.

## Before you start

1. Make a [queue](help:call-queues) with your agents.
2. Make an [outgoing route](help:outbound-routes) that can reach the numbers on your list.
3. Ask your phone company how many calls your line allows at the same time.

## Run a campaign

![auto-dialer](A campaign and the results of its calls)

1. Open **Modules → Call centre** and click **New campaign**.
2. Enter a name and choose the queue that talks to the customers.
3. Choose how to call. See the table below.
4. Set the number of calls at the same time, the tries per number and the calling hours.
5. Under **Numbers to call**, type or paste the numbers, or choose a file. Then click **Save**.
6. Click the green start button.

The list can be in either form:

- One person per line: `03001234567, Ali Raza, Invoice 1204`. The agent sees the name and the information.
- Only numbers, separated by commas: `03001234567, 03011234567, 03021234567`

From Excel, save the sheet as CSV. Add more people later with the people button in the table.

| How to call | What happens | Good for |
|---|---|---|
| Customer first | The dialer calls the customer. When he answers, a free agent gets the call | Many short calls |
| Agent first | The agent's phone rings, then the customer is called | Fewer, important calls. The customer never waits |

The dialer never starts more calls than there are free agents or lines. A number that was busy or not answered is tried again later. You can also send the customers to a [voice menu](help:ivr-menu), for example to play a reminder.

**Download results** gives you a file with the result of every number.

## People who don't want to be called

Add their numbers on the **Do not call** tab: type them, paste them or choose a file, one per line or separated by commas. No campaign calls them. **Find** shows whether a number is in the list. When an agent chooses **Do not call again**, the number is added by itself. The PBX doesn't know PTA's register, so take those numbers out of your list yourself.

## The agent screen

![agent-screen](What an agent sees during a campaign call)

1. On the **Agents** tab, choose an extension and click **Make the address**.
2. Send the address to that agent only. It works like a password.
3. The agent opens it in a browser and clicks **Start work**.

The screen shows who is calling, for ordinary calls too. After a campaign call the agent chooses a result, writes a note or sets a time to call back. **Take a break** stops calls from the queues and campaigns.

The agent's computer must be able to open the PBX on the network. If the [firewall](help:firewall) blocks it, allow web access for the agents' network.

## Connect your CRM

Everything is on the **CRM** tab. You can use one part or all three.

| Part | What it does | What your CRM needs |
|---|---|---|
| Customer page | Opens the customer in a second browser tab when the phone rings | A web address that finds a customer by phone number |
| Name search | Shows the customer's name to the agent | An address that answers in JSON |
| Call messages | Tells the CRM when a call rings, is answered and ends, and what the agent chose | An address that accepts JSON messages |

These parts go into the addresses: `{number}` is 03001234567, `{intl}` is 923001234567, `{last9}` is 001234567 and `{id}` is the customer's id from the name search.

### Example: Dolibarr

| Field | Value |
|---|---|
| Address of the customer page | `https://crm.example.com/societe/card.php?socid={id}` |
| Address of the search | `https://crm.example.com/api/index.php/thirdparties?limit=1&sqlfilters=(t.phone:like:'%25{last9}')` |
| Name of the key header | `DOLAPIKEY` |
| Key | The API key of a Dolibarr user who may only read third parties |
| Place of the name | `0.name` |
| Place of the customer id | `0.id` |

Numbers in Dolibarr must be stored without spaces for this search. Without the name search, use `https://crm.example.com/societe/list.php?search_all={last9}` as the customer page.

### For your programmer

Messages are sent as JSON with POST. `event` is `ringing`, `answered`, `ended` or `outcome`. The header `X-SmartVoIP-Signature` holds `sha256=` and the HMAC-SHA256 of the message, made with your secret.

@@ dialplan-applications | Modules | Dialplan applications | Your own call programs, for experts.
A dialplan application is a small program with its own number, written in PHP or Asterisk dialplan. For example, it could read out an order status.

The PBX includes some examples:

| Number | What it does |
|---|---|
| `10003246` | Echo test: you hear your own voice. Use it to check sound quality |
| `000063` | Reads out your extension number |
| `000064` | Plays a test tone |

A mistake in an application can stop calls. Test new ones outside office hours. We also write applications to order.

@@ update | Maintenance | PBX update | How SmartVoIP-PBX is updated.
We test each new version and install it for you, or send you the file with instructions. The PBX doesn't look for updates by itself.

> **Never install a MikoPBX update file on SmartVoIP-PBX.** It would replace SmartVoIP-PBX with a different product. Use only files from Smart IT Solutions.

## Before an update

1. Choose a time when nobody needs the phones.
2. Make a [backup](help:backup), or ask us to make one.
3. Note the current version, shown at the bottom right of every page.

If your system runs in a container, see [Update a container](help:update-lxc).

@@ update-lxc | Maintenance | Update a container | For systems that run in Docker or LXC.
A container isn't updated from its web page. The container is replaced, and your data stays in the storage outside it.

1. Copy our update file and `smartvoip.sh` to the server.
2. Sign in to the server as root and run `bash smartvoip.sh update smartvoip-update-2.tar.gz`, with the name of your file.
3. Wait about two minutes. Phones don't work during this time.
4. Sign in to the web page and reload it.

The tool makes a [backup](help:backup) first. If the new version doesn't start, it starts the old one again.

@@ backup | Maintenance | Backup and restore | Get everything back after a crash.
The PBX copies its settings every hour, but to its own disk. If that disk fails, those copies are lost too. Use our tool `smartvoip.sh` on the server, and keep a copy on another machine.

It saves settings, modules with their data, call history, recordings, your own sounds and the program itself. Calls go on while it works.

## Save every night

Sign in to the server as root, in the folder with `smartvoip.sh`.

1. Make the first backup: `bash smartvoip.sh backup`
2. Repeat it every night at 02:30: `bash smartvoip.sh schedule 02:30`

The backups are in `/var/backups/smartvoip`. The last 14 days are kept, and recordings are added to one folder.

## Keep a copy on another machine

For a network disk (NAS) or a USB disk, mount it on the server and add its folder:

`bash smartvoip.sh schedule 02:30 /mnt/nas`

For another Linux server with an SSH key:

`bash smartvoip.sh schedule 02:30 backup@192.168.1.30:/backup/pbx`

Or copy the folder `/var/backups/smartvoip` to your computer with WinSCP once a week.

> The backup contains passwords, phone numbers and recordings. Keep it where only trusted people can open it.

## Restore on a new server

1. Install Linux and Docker, as for a new PBX. Give the server the address of the old one.
2. Copy the whole backup folder to it, for example to `/root/smartvoip`.
3. Run `bash /root/smartvoip/smartvoip.sh restore /root/smartvoip`

The newest backup is used. For an older one, add its date: `restore /root/smartvoip 2027-01-15`. The tool stops if a PBX is already there, so it can't overwrite one.

> Try a restore once on a spare computer, without connecting it to your phone lines. A backup that was never tried may not help you.

@@ system-diagnostic | Maintenance | System logs | Collect information about a problem.
Open **Maintenance → System logs**.

- **View logs** shows the log files. You can filter them by phone number or text.
- **System information** shows the hardware, network and versions.
- **Network packet capture** records network traffic while you repeat the problem.

To send us the logs of a failed call: start the capture, make the call, stop the capture and download the archive. Tell us the time and both phone numbers.

> The archive contains phone numbers and network details. Send it only to people you trust.

@@ storage | Maintenance | Storage | Disk space and how long recordings are kept.
**Storage information** shows what uses the disk. Call recordings usually take the most.

- **Recording retention period** sets when old recordings are deleted.
- **Cloud storage S3** can move older recordings to your own S3 storage. Set how long they also stay on the PBX.

> Deleted recordings can't be brought back. Before you shorten the period, download the ones you must keep.

@@ restart | Maintenance | Restart | Restart or shut down the PBX.
Open **Maintenance → Restart**. The page shows the calls in progress.

> Restarting or shutting down ends every call straight away. Choose a quiet time.

Phones connect again by themselves after a restart. After **Shutdown**, someone must press the power button on the server.

@@ network | Network and firewall | Network interfaces | The PBX's own network address.
Open **Network and Firewall → Network interfaces**. Give the PBX a fixed address, because every phone uses it.

> A wrong address cuts you off from the web page. Write down the old settings first, and make changes only when you can reach the server itself.

## If the PBX is behind a router

Turn on **This PBX is located behind a NAT router** when an internet provider or outside phone connects through your router. Enter the router's public address. This cures most cases where one side can't hear the other.

@@ firewall | Network and firewall | Network firewall | Choose which networks may use the PBX.
![firewall-index](The firewall page. This example runs in Docker, which shows an extra message)

1. Open **Network and Firewall → Network firewall**.
2. Click **Add new subnet** and add your office network first, for example `192.168.1.0/24`. Allow web access and SIP.
3. Add your VPN network and your phone line provider's address. The provider needs only SIP.
4. Check that your own computer is inside one of the allowed networks.
5. Turn on **Firewall and intrusion protection enabled**.

> If you turn the firewall on before you add your own network, you can lock yourself out.

@@ fail2-ban | Network and firewall | Intrusion protection | Blocks addresses that guess passwords.
After too many wrong passwords, the PBX blocks the address for a while.

- **Security settings:** choose the protection level.
- **Trusted addresses:** these are never blocked. Add your office's fixed address, never a whole public network.
- **Blocked addresses:** shows what is blocked now. Remove an address here if you blocked a colleague by mistake.

If a phone was blocked, correct its password before you unblock it. Otherwise it is blocked again.

@@ general-settings | System | General settings | Name, recording, transfer keys and passwords.
| Tab | What you set there |
|---|---|
| Main | System name, language of voice messages, length of extension numbers |
| Call Recording | Recording of calls, and the message that callers hear first |
| Call transfers | Keys for transfer, parking and pickup |
| SIP | Ports and connection times for phones |
| Audio/Video codecs | Sound formats and their order |
| AMI&ARI | Connections for other programs |
| SSH | Access for technicians |
| HTTP/HTTPS | Web page ports and certificate |
| WEB interface password | The admin password |

Three digits for extensions are enough for up to about 900 people. Use four digits in larger organisations.

> **System settings deletion** erases everything: staff, settings, call history and recordings. It can't be undone.

@@ time-settings | System | Date and time | Time zone and clock.
1. Open **System → Date and time**.
2. The timezone is `Asia/Karachi`. Change it only for an office abroad.
3. Keep the NTP servers if the PBX has internet access. They keep the clock right.
4. Without internet access, turn on **Adjust time manually** and set the time, or enter a time server on your own network.

A wrong clock gives wrong call reports and applies [off-work rules](help:off-work-times) at the wrong time.

@@ mail-settings | System | Mail and notifications | Send missed calls and voicemail by email.
![mail-settings-modify](Mail settings)

1. On the **SMTP Settings** tab, enter your mail server, port, user name and password. Port `587` uses STARTTLS and port `465` uses SSL/TLS.
2. Save, then click **Send Test Email**.
3. On the **General Settings** tab, turn on the messages you want: missed calls, voicemail, logins or system messages.

Voicemail and missed calls can also go to one shared address, such as `office@yourcompany.com`.

Google and Microsoft accounts may refuse an ordinary password. Choose **OAuth2** for them.

@@ asterisk-managers | System | AMI access | Connect other programs, for experts.
AMI lets another program, such as a CRM or a dialler, watch and control calls.

1. Open **System → AMI access** and click **Add AMI user**.
2. Enter a user name and a long password.
3. Give only the rights the program needs.
4. Choose a **Network filter** so that only that program's computer can connect.

AMI passwords travel over the network without encryption. Never open AMI to the internet.

@@ asterisk-rest-users | System | ARI access | Build your own call programs, for experts.
ARI is a web interface for programs that handle calls themselves.

1. Turn on **Use ARI interface** in [General settings](help:general-settings), on the AMI&ARI tab.
2. Add a user on the ARI page, with a long password.
3. Give your developer the address, user name and password.

For staff lists, call history and settings, use the REST API with an [API key](help:api-keys) instead.

@@ custom-files | System | System file customization | Change configuration files, for experts.
This page changes the files that the PBX creates for Asterisk and the system. You can add text to a file, replace it or change it with a script.

> A mistake here can stop all calls or lock you out. Note every change, make one change at a time and test it.

Ask us before you use this page on a system we support.

@@ api-keys | System | API keys | Give another program limited access.
![api-keys-index](The list of API keys)

1. Open **System → API keys** and click **Add API Key**.
2. Enter what the key is for, such as "CRM".
3. Copy the key now. It isn't shown again.
4. Choose a **Network filter** if the program always uses the same address.
5. Leave **Full access permissions** off, and choose "Read" for the parts it needs.
6. Click **Save**.

> Never give "Read and write" on `/api/v3/system`. It includes running commands on the PBX.

Delete a key as soon as it isn't needed.

@@ licensing | System | Licences | No licence key is needed.
SmartVoIP-PBX and our [modules](help:pbx-extension-modules) need no licence key.

SmartVoIP-PBX includes open-source software under the GNU General Public License. If we delivered a system to you, you can ask us for its source code at [sales@sits.com.pk](mailto:sales@sits.com.pk).
