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

> Remove the sample staff, queues, menu and "Demo provider" when your own are working.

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
3. Add the mobile number and email address if you want calls and messages to reach them there.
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

Landlines need an FXO gateway, a small box with sockets for the lines. The gateway connects to the PBX as a SIP provider. We can supply it and set it up.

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

@@ pbx-extension-modules | Modules | Module marketplace | Extra functions from the MikoPBX marketplace.
Modules add functions to the PBX. The marketplace belongs to MIKO, the makers of MikoPBX, on which SmartVoIP-PBX is based. Some modules are free and others need a licence from them.

- The PBX needs internet access to show and install marketplace modules.
- Registering sends your company's contact details and system information to MIKO.
- Install a module only if you need it, and make a backup first.

You can also install a module from a file with **Upload new module**. Use only files from a source you trust, because a module has full control of the PBX. Ask us before adding one to a system we support.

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
2. Make a backup, or ask us to make one.
3. Note the current version, shown at the bottom right of every page.

If your system runs in a container, see [Update a container](help:update-lxc).

@@ update-lxc | Maintenance | Update a container | For systems that run in Docker or LXC.
A container isn't updated from its web page. The container is replaced, and your data stays in the storage folders outside it.

1. Make a backup of the storage folders.
2. Load the new SmartVoIP-PBX image from us.
3. Stop and remove the old container. **Don't delete its storage folders.**
4. Start a new container from the new image with the same storage folders and settings.
5. Sign in and check the version at the bottom right of the page.

Not sure where the storage folders are? Stop and [contact support](page:contact) before you remove anything.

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
2. Choose `Asia/Karachi` as the timezone.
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

@@ licensing | System | Licences | Licences for marketplace modules.
SmartVoIP-PBX itself needs no licence key. The licence page is only for paid modules from the [module marketplace](help:pbx-extension-modules), which belongs to MIKO.

SmartVoIP-PBX includes open-source software under the GNU General Public License. If we delivered a system to you, you can ask us for its source code at [sales@sits.com.pk](mailto:sales@sits.com.pk).
