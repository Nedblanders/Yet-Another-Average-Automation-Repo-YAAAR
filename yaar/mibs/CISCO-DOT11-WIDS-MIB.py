# SNMP MIB module (CISCO-DOT11-WIDS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-WIDS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:19 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoDot11WidsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456)
)
if mibBuilder.loadTexts:
    ciscoDot11WidsMIB.setRevisions(
        ("2004-11-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDot11WidsMIB.setLastUpdated("200411300000Z")
if mibBuilder.loadTexts:
    ciscoDot11WidsMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoDot11WidsMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11WidsMIB.setDescription("This MIB is intended to be implemented on the following IOS based network entities for the purpose of providing network management stations information about the various attempts to compromise the security in the 802.11-based wireless networks. (i) 802.11 Access Points that accept wireless client associations. The MIB reports the information about the following attacks that can happen either at the initial authentication phase or during normal data communication between the client and the AP. EAPOL flooding - This is an attempt made by an invalid 802.11 client to send too many EAPOL-Start messages and bring the authentication services on the Authenticator, typically the AP, down. BlackListing - This is the process of marking a client as invalid when its authentication attempts fail. The client is put in a list when its authentication attempt fails for the first time. If the number of consecutive failed authentication attempts reach a threshold, any subsequent authentication requests made by the client will be rejected from that point for a configurable period of time. Protection Failures - These kind of failures happen when the attacker injects invalid packets onto the wireless network thereby corrupting the 802.11 data traffic between an AP and its associated wireless clients. The administrator, through the NMS, can configure the thresholds on the AP using this MIB to enable the AP detect the EAPOL flood attacks and provide related statistics to the NMS. To detect protection failures, the AP provides the relevant statistics about the protection errors in the form of MIB objects, which are compared against the thresholds configured on the NMS and appropriate events are raised by the NMS, if thresholds are found to be exceeded. The hierarchy of the AP and MNs is as follows. +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ + + + + + + + + + AP + + AP + + AP + + AP + + + + + + + + + +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . \\/ \\/ \\/ \\/ \\/ +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ The wireless connections are represented as dotted lines in the above diagram. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Service Set Identifier (SSID) The Radio Service Set ID that is used by the mobile wireless clients for identification during the association with the APs. Temporal Key Integrity Protocol (TKIP) A security protocol defined to enhance the limitations of WEP. Message Integrity Check and per-packet keying on all WEP-encrypted frames are two significant enhancements provided by TKIP to WEP. Counter mode with CBC-MAC Protocol (CCMP) A security protocol that uses the counter mode in conjunction with cipher block chaining. This method divides the data into blocks, encrypts the first block, XORs the results with the second block, encrypts the result, XORs the result with the next block and continues till all the blocks are processed. This way, this protocol derives a 64-bit MIC which is appended to the plaintext data which is again encrypted using the counter mode. Message Integrity Check (MIC) The Message Integrity Check is an improvement over the Integrity Check Function (ICV) of the 802.11 standard. MIC adds two new fields to the wireless frames - a sequence number field for detecting out-of-order frames and a MIC field to provide a frame integrity check to overcome the mathematical shortcomings of the ICV. 802.1x The IEEE ratified standard for enforcing port based access control. This was originally intended for use on wired LANs and later extended for use in 802.11 WLAN environments. This defines an architecture with three main parts - a supplicant (Ex. an 802.11 wireless client), an authenticator (the AP) and an authentication server(a Radius server). The authenticator passes messages back and forth between the supplicant and the authentication server to enable the supplicant get authenticated to the network. Extensible Authentication Protocol Over LAN (EAPOL) This is an encapsulation method defined by 802.1x passing EAP packets over Ethernet frames. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDot11WidsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDot11WidsMIBNotifs = _CiscoDot11WidsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 0)
)
_CiscoDot11WidsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDot11WidsMIBObjects = _CiscoDot11WidsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1)
)
_CiscoDot11WidsAuthFailures_ObjectIdentity = ObjectIdentity
ciscoDot11WidsAuthFailures = _CiscoDot11WidsAuthFailures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1)
)
_CDot11WidsFloodDetectEnable_Type = TruthValue
_CDot11WidsFloodDetectEnable_Object = MibScalar
cDot11WidsFloodDetectEnable = _CDot11WidsFloodDetectEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 1),
    _CDot11WidsFloodDetectEnable_Type()
)
cDot11WidsFloodDetectEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11WidsFloodDetectEnable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsFloodDetectEnable.setDescription("This object is used to enable or disable the WIDS flood detection feature. Set this MIB object to 'true' to enable the flood detection and 'false' to disable it. Note that the values configured through cDot11WidsFloodThreshold and cDot11WidsEapolFloodInterval take effect only if flood detection is enabled through this MIB object. ")


class _CDot11WidsEapolFloodThreshold_Type(Unsigned32):
    """Custom type cDot11WidsEapolFloodThreshold based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 512),
    )


_CDot11WidsEapolFloodThreshold_Type.__name__ = "Unsigned32"
_CDot11WidsEapolFloodThreshold_Object = MibScalar
cDot11WidsEapolFloodThreshold = _CDot11WidsEapolFloodThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 2),
    _CDot11WidsEapolFloodThreshold_Type()
)
cDot11WidsEapolFloodThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodThreshold.setUnits("attempts")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodThreshold.setDescription("This object specifies the maximum number of authentication attempts allowed for all the clients taken together in the interval specified by cDot11WidsEapolFloodInterval. The attempts include both the successful as well as failed attempts. ")


class _CDot11WidsEapolFloodInterval_Type(Unsigned32):
    """Custom type cDot11WidsEapolFloodInterval based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_CDot11WidsEapolFloodInterval_Type.__name__ = "Unsigned32"
_CDot11WidsEapolFloodInterval_Object = MibScalar
cDot11WidsEapolFloodInterval = _CDot11WidsEapolFloodInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 3),
    _CDot11WidsEapolFloodInterval_Type()
)
cDot11WidsEapolFloodInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodInterval.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodInterval.setDescription("This object specifies the time duration for which the client authentication attempts have to be monitored for detecting the flood attack. ")


class _CDot11WidsBlackListThreshold_Type(Unsigned32):
    """Custom type cDot11WidsBlackListThreshold based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 512),
    )


_CDot11WidsBlackListThreshold_Type.__name__ = "Unsigned32"
_CDot11WidsBlackListThreshold_Object = MibScalar
cDot11WidsBlackListThreshold = _CDot11WidsBlackListThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 4),
    _CDot11WidsBlackListThreshold_Type()
)
cDot11WidsBlackListThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11WidsBlackListThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListThreshold.setUnits("attempts")
if mibBuilder.loadTexts:
    cDot11WidsBlackListThreshold.setDescription("This object configures the maximum threshold on the number of unsuccessful authentication attempts, that can be made by a particular client. Once the threshold is reached, the client is retained in the list for a period of time equal to the value configured through cDot11WidsBlackListDuration, during which its attempts to get authenticated are blocked. ")


class _CDot11WidsBlackListDuration_Type(Unsigned32):
    """Custom type cDot11WidsBlackListDuration based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_CDot11WidsBlackListDuration_Type.__name__ = "Unsigned32"
_CDot11WidsBlackListDuration_Object = MibScalar
cDot11WidsBlackListDuration = _CDot11WidsBlackListDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 5),
    _CDot11WidsBlackListDuration_Type()
)
cDot11WidsBlackListDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11WidsBlackListDuration.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cDot11WidsBlackListDuration.setDescription("This object indicates the time duration for which a particular client has to be kept in the black list after the number of unsuccessful attempts reach the threshold given by cDot11WidsBlackListThreshold. ")


class _CDot11WidsFloodMaxEntriesPerIntf_Type(Integer32):
    """Custom type cDot11WidsFloodMaxEntriesPerIntf based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CDot11WidsFloodMaxEntriesPerIntf_Type.__name__ = "Integer32"
_CDot11WidsFloodMaxEntriesPerIntf_Object = MibScalar
cDot11WidsFloodMaxEntriesPerIntf = _CDot11WidsFloodMaxEntriesPerIntf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 6),
    _CDot11WidsFloodMaxEntriesPerIntf_Type()
)
cDot11WidsFloodMaxEntriesPerIntf.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11WidsFloodMaxEntriesPerIntf.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsFloodMaxEntriesPerIntf.setDescription("This object indicates the maximum number of entries that can be held for a particular 802.11 radio interface identified by ifIndex. ")
_CDot11WidsEapolFloodTable_Object = MibTable
cDot11WidsEapolFloodTable = _CDot11WidsEapolFloodTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodTable.setDescription("This table gives the statistics on the EAPOL flood attacks observed at this radio interface. An entry in this table is created by the agent when this 802.11 station detects an EAPOL flood attack. All the columns in the entries except the cDot11WidsEapolFloodStopTime are populated when the attack is observed first. The object cDot11WidsEapolFloodStopTime is populated when no flood conditions are observed following the initial observation at the time indicated by cDot11WidsEapolFloodStartTime. This can be illustrated by the following example. Assume that the monitoring interval is configured to 1 minute through the cDot11WidsEapolFloodInterval object and the number of attempts is set to 5. At the end of the first minute after this configuration is made, client c1 is found to have made 4 attempts and another client c2 have made 3. Hence, in total, the attempt count exceeds 7 and the agent adds a new row to this table. The cDot11WidsFloodStopTime carries a value of 0 at this point in the newly added row. The MIB object cDot11WidsEapolFloodClientMac at this point holds the MAC address of c1 and cDot11WidsEapolFloodClientCount holds the value of 4. At the end of the second interval, assume that the clients are found to have made only 4 attempts in total with c1 and c2 making 3 and 1 attempt(s) respectively. Now the total count is not found to exceed the threshold. Hence the flood is observed to be stopped. The object cDot11WidsEapolFloodStopTime is now populated with this time at which the flood is observed to be stopped. The MIB object cDot11WidsEapolFloodClientMac at this point holds c1's MAC address and cDot11WidsEapolFloodClientCount would hold a value of 7. If the count is found to exceed in the next interval, it will be treated as a beginning of a new flood event and hence a new entry will be created for the same. Assume the case where, at the end of the second interval, the total count continues at the rate above the threshold, with c1 making 5 and c2 making 2 attempts respectively. Since the flood is not observed to be stopped, the object cDot11WidsFloodStopTime continues to hold a value of zero. The agent at anytime will retain only the most recent and maximum number of entries, as given by cDot11WidsFloodMaxEntriesPerIntf, for a particular value of ifIndex. The older entries are purged automatically when the number of entries for a particular ifIndex reaches its maximum. This table has a expansion dependent relationship with ifTable defined in IF-MIB. There exists a row in this table corresponding to the row for each interface of iftype ieee80211(71) found in ifTable. cDot11WidsEapolFloodIndex acts as the expansion index. ")
_CDot11WidsEapolFloodEntry_Object = MibTableRow
cDot11WidsEapolFloodEntry = _CDot11WidsEapolFloodEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1)
)
cDot11WidsEapolFloodEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodIndex"),
)
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodEntry.setDescription("An entry holds the statistics about one instance of EAPOL flood attack observed at this particular radio interface. ")


class _CDot11WidsEapolFloodIndex_Type(Unsigned32):
    """Custom type cDot11WidsEapolFloodIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CDot11WidsEapolFloodIndex_Type.__name__ = "Unsigned32"
_CDot11WidsEapolFloodIndex_Object = MibTableColumn
cDot11WidsEapolFloodIndex = _CDot11WidsEapolFloodIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1, 1),
    _CDot11WidsEapolFloodIndex_Type()
)
cDot11WidsEapolFloodIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodIndex.setDescription("This object identifies the set of information about one instance of an EAPOL flood event observed at this radio interface between the start and stop times indicated by cDot11WidsEapolFloodStartTime and cDot11WidsEapolFloodStopTime. ")
_CDot11WidsEapolFloodClientMac_Type = MacAddress
_CDot11WidsEapolFloodClientMac_Object = MibTableColumn
cDot11WidsEapolFloodClientMac = _CDot11WidsEapolFloodClientMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1, 2),
    _CDot11WidsEapolFloodClientMac_Type()
)
cDot11WidsEapolFloodClientMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodClientMac.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodClientMac.setDescription("This object identifies the MAC address of the wireless client that has made the maximum number of authentication attempts in the duration specified by the cDot11WidsEapolFloodInterval object. At the end of each interval time indicated by cDot11WidsFloodInterval, the 802.11 station checks whether the total count of the number of authentication attempts made by all the clients exceed the threshold configured through the object cDot11WidsEapolFloodThreshold. If yes, then the agent populates this MIB object with the MAC of the wireless client that has made the maximum number of authentication attempts in that interval. When the flood event is observed to be stopped, as indicated by a non-zero value for the cDot11WidsEapolFloodStopTime object, this object indicates the MAC of the wireless client that has made the maximum number of attempts for the entire duration of the flood observed between the times indicated by the objects cDot11WidsEapolFloodStartTime and cDot11WidsEapolFloodStopTime respectively. ")
_CDot11WidsEapolFloodClientCount_Type = Unsigned32
_CDot11WidsEapolFloodClientCount_Object = MibTableColumn
cDot11WidsEapolFloodClientCount = _CDot11WidsEapolFloodClientCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1, 3),
    _CDot11WidsEapolFloodClientCount_Type()
)
cDot11WidsEapolFloodClientCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodClientCount.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodClientCount.setDescription("This object provides the count associated with the client with largest number of attempts in the last interval. When the flood event is observed to be stopped, as indicated by a non-zero value for the cDot11WidsEapolFloodStopTime object, this object gives the count associated with the client with the largest number of attempts, for the entire duration of the flood observed between the times indicated by the objects cDot11WidsEapolFloodStartTime and cDot11WidsEapolFloodStopTime respectively. ")
_CDot11WidsEapolFloodStartTime_Type = TimeStamp
_CDot11WidsEapolFloodStartTime_Object = MibTableColumn
cDot11WidsEapolFloodStartTime = _CDot11WidsEapolFloodStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1, 4),
    _CDot11WidsEapolFloodStartTime_Type()
)
cDot11WidsEapolFloodStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodStartTime.setDescription("This object indicates the time at which the EAPOL flood event identified by one entry of this table was observed first at this radio interface. ")
_CDot11WidsEapolFloodStopTime_Type = TimeStamp
_CDot11WidsEapolFloodStopTime_Object = MibTableColumn
cDot11WidsEapolFloodStopTime = _CDot11WidsEapolFloodStopTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1, 5),
    _CDot11WidsEapolFloodStopTime_Type()
)
cDot11WidsEapolFloodStopTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodStopTime.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodStopTime.setDescription("This object indicates the time at which the the EAPOL flood event observed first at the time indicated by cDot11WidsEapolFloodStartTime has stopped. If this 802.11 station finds that the flood conditions observed in the one or more prior intervals has ceased, it marks the flood event as stopped at the time indicated by this object. That the flood has ceased is indicated by the number of authentication attempts dropping below the value specified by the cDot11WidsEapolFloodThreshold object. A value of 0 for this object indicates that the number of authentication attempts continue to exceed the value specified by the cDot11WidsEapolFloodThreshold object. ")
_CDot11WidsEapolFloodTotalCount_Type = Counter32
_CDot11WidsEapolFloodTotalCount_Object = MibTableColumn
cDot11WidsEapolFloodTotalCount = _CDot11WidsEapolFloodTotalCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 7, 1, 6),
    _CDot11WidsEapolFloodTotalCount_Type()
)
cDot11WidsEapolFloodTotalCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodTotalCount.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsEapolFloodTotalCount.setDescription("This object gives the accumulated count of the number of authentication attempts made by all the clients at the time of query. ")
_CDot11WidsBlackListTable_Object = MibTable
cDot11WidsBlackListTable = _CDot11WidsBlackListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cDot11WidsBlackListTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListTable.setDescription("This table gives the information about the 802.11 wireless clients that have been blacklisted while attempting to get authenticated with this 802.11 station at this radio interface. An entry is added to this table when the number of consecutive failed authentication attempts made by a client equals the value configured through cDot11WidsBlackListThreshold. The client will then be blocked from getting authenticated for a time period equal to the value configured through cDot11WidsBlackListDuration. After this time elapses, the client is taken off from the list and the agent automatically removes the entry corresponding to that client from this table. This table has a expansion dependent relationship on the ifTable. For each entry in this table, there exists at least an entry in the ifTable of ifType ieee80211(71). cDot11BlackListIndex acts as the expansion index. ")
_CDot11WidsBlackListEntry_Object = MibTableRow
cDot11WidsBlackListEntry = _CDot11WidsBlackListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 8, 1)
)
cDot11WidsBlackListEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-DOT11-WIDS-MIB", "cDot11WidsBlackListClientMac"),
)
if mibBuilder.loadTexts:
    cDot11WidsBlackListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListEntry.setDescription("Each entry holds the information about one 802.11 wireless client that has been blacklisted when attempting to get authenticated with this 802.11 station at this radio interface. ")
_CDot11WidsBlackListClientMac_Type = MacAddress
_CDot11WidsBlackListClientMac_Object = MibTableColumn
cDot11WidsBlackListClientMac = _CDot11WidsBlackListClientMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 8, 1, 1),
    _CDot11WidsBlackListClientMac_Type()
)
cDot11WidsBlackListClientMac.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11WidsBlackListClientMac.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListClientMac.setDescription("This object indicates the Mac Address of the blacklisted client. ")
_CDot11WidsBlackListAttemptCount_Type = Counter32
_CDot11WidsBlackListAttemptCount_Object = MibTableColumn
cDot11WidsBlackListAttemptCount = _CDot11WidsBlackListAttemptCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 8, 1, 2),
    _CDot11WidsBlackListAttemptCount_Type()
)
cDot11WidsBlackListAttemptCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsBlackListAttemptCount.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListAttemptCount.setDescription("This object counts the total number of attempts made by the client identified by cDot11WidsBlackListClientMac to get authenticated with the 802.11 station through this radio interface. ")
_CDot11WidsBlackListTime_Type = TimeStamp
_CDot11WidsBlackListTime_Object = MibTableColumn
cDot11WidsBlackListTime = _CDot11WidsBlackListTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 1, 8, 1, 3),
    _CDot11WidsBlackListTime_Type()
)
cDot11WidsBlackListTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsBlackListTime.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsBlackListTime.setDescription("This object indicates the time at which the client was blacklisted after failing in its attempt to get authenticated with this 802.11 station at this radio interface. ")
_CiscoDot11WidsProtectFailures_ObjectIdentity = ObjectIdentity
ciscoDot11WidsProtectFailures = _CiscoDot11WidsProtectFailures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2)
)
_CDot11WidsProtectFailClientTable_Object = MibTable
cDot11WidsProtectFailClientTable = _CDot11WidsProtectFailClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cDot11WidsProtectFailClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsProtectFailClientTable.setDescription("This table gives the statistics on the various protection failures occurred during the data communication of this 802.11 station with a particular client currently associated at this dot11 interface. Note that the agent populates this table with an entry for an associated client if and only if at least one of the error statistics, as reported by the counter-type objects of this table, has a non-zero value. This table has a expansion dependent relationship on the ifTable. For each entry in this table, there exists at least an entry in the ifTable of ifType ieee80211(71). cDot11WidsSsid and cDot11WidsClientMacAddress act as the expansion indices. ")
_CDot11WidsProtectFailClientEntry_Object = MibTableRow
cDot11WidsProtectFailClientEntry = _CDot11WidsProtectFailClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1)
)
cDot11WidsProtectFailClientEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-DOT11-WIDS-MIB", "cDot11WidsSsid"),
    (0, "CISCO-DOT11-WIDS-MIB", "cDot11WidsClientMacAddress"),
)
if mibBuilder.loadTexts:
    cDot11WidsProtectFailClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsProtectFailClientEntry.setDescription("Each entry holds the information about the protection failures observed at this radio interface when this 802.11 station communicates with its associated client identified by cDot11WidsClientMacAddress at the interface identified by ifIndex. The clients are grouped according to the SSIDs they use for their association with the dot11 interface. ")


class _CDot11WidsSsid_Type(OctetString):
    """Custom type cDot11WidsSsid based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CDot11WidsSsid_Type.__name__ = "OctetString"
_CDot11WidsSsid_Object = MibTableColumn
cDot11WidsSsid = _CDot11WidsSsid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 1),
    _CDot11WidsSsid_Type()
)
cDot11WidsSsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11WidsSsid.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsSsid.setDescription("This object specifies one of the SSIDs of this radio interface using which the client has associated with the 802.11 station. ")
_CDot11WidsClientMacAddress_Type = MacAddress
_CDot11WidsClientMacAddress_Object = MibTableColumn
cDot11WidsClientMacAddress = _CDot11WidsClientMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 2),
    _CDot11WidsClientMacAddress_Type()
)
cDot11WidsClientMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11WidsClientMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsClientMacAddress.setDescription("This object identifies the MAC address of the associated client to which this set of statistics are applicable. ")


class _CDot11WidsSelPairWiseCipher_Type(OctetString):
    """Custom type cDot11WidsSelPairWiseCipher based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CDot11WidsSelPairWiseCipher_Type.__name__ = "OctetString"
_CDot11WidsSelPairWiseCipher_Object = MibTableColumn
cDot11WidsSelPairWiseCipher = _CDot11WidsSelPairWiseCipher_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 3),
    _CDot11WidsSelPairWiseCipher_Type()
)
cDot11WidsSelPairWiseCipher.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsSelPairWiseCipher.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsSelPairWiseCipher.setReference("Section 7.3.2.25.1, 802.11i Amendment 6: Medium Access Control(MAC) Security Enhancements. ")
if mibBuilder.loadTexts:
    cDot11WidsSelPairWiseCipher.setDescription("This object identifies the pairwise cipher used by the client identified by cDot11WidsClientMacAddress during its association with this 802.11 station at the interface identified by ifIndex. ")
_CDot11WidsTkipIcvErrors_Type = Counter32
_CDot11WidsTkipIcvErrors_Object = MibTableColumn
cDot11WidsTkipIcvErrors = _CDot11WidsTkipIcvErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 4),
    _CDot11WidsTkipIcvErrors_Type()
)
cDot11WidsTkipIcvErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsTkipIcvErrors.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsTkipIcvErrors.setDescription("This object counts the total number of TKIP ICV Errors observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsTkipLocalMicFailures_Type = Counter32
_CDot11WidsTkipLocalMicFailures_Object = MibTableColumn
cDot11WidsTkipLocalMicFailures = _CDot11WidsTkipLocalMicFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 5),
    _CDot11WidsTkipLocalMicFailures_Type()
)
cDot11WidsTkipLocalMicFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsTkipLocalMicFailures.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsTkipLocalMicFailures.setDescription("This object counts the total number of TKIP local MIC failures observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsTkipRemoteMicFailures_Type = Counter32
_CDot11WidsTkipRemoteMicFailures_Object = MibTableColumn
cDot11WidsTkipRemoteMicFailures = _CDot11WidsTkipRemoteMicFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 6),
    _CDot11WidsTkipRemoteMicFailures_Type()
)
cDot11WidsTkipRemoteMicFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsTkipRemoteMicFailures.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsTkipRemoteMicFailures.setDescription("This object counts the total number of TKIP remote MIC failures observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsCcmpReplays_Type = Counter32
_CDot11WidsCcmpReplays_Object = MibTableColumn
cDot11WidsCcmpReplays = _CDot11WidsCcmpReplays_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 7),
    _CDot11WidsCcmpReplays_Type()
)
cDot11WidsCcmpReplays.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsCcmpReplays.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsCcmpReplays.setDescription("This object counts the total number of CCMP replay failures observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsCcmpDecryptErrors_Type = Counter32
_CDot11WidsCcmpDecryptErrors_Object = MibTableColumn
cDot11WidsCcmpDecryptErrors = _CDot11WidsCcmpDecryptErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 8),
    _CDot11WidsCcmpDecryptErrors_Type()
)
cDot11WidsCcmpDecryptErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsCcmpDecryptErrors.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsCcmpDecryptErrors.setDescription("This object counts the total number of CCMP decryption failures observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsTkipReplays_Type = Counter32
_CDot11WidsTkipReplays_Object = MibTableColumn
cDot11WidsTkipReplays = _CDot11WidsTkipReplays_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 9),
    _CDot11WidsTkipReplays_Type()
)
cDot11WidsTkipReplays.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsTkipReplays.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsTkipReplays.setDescription("This object counts the total number of TKIP replay failures observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsWepReplays_Type = Counter32
_CDot11WidsWepReplays_Object = MibTableColumn
cDot11WidsWepReplays = _CDot11WidsWepReplays_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 10),
    _CDot11WidsWepReplays_Type()
)
cDot11WidsWepReplays.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsWepReplays.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsWepReplays.setDescription("This object counts the total number of WEP Replay errors observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsWepIcvErrors_Type = Counter32
_CDot11WidsWepIcvErrors_Object = MibTableColumn
cDot11WidsWepIcvErrors = _CDot11WidsWepIcvErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 11),
    _CDot11WidsWepIcvErrors_Type()
)
cDot11WidsWepIcvErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsWepIcvErrors.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsWepIcvErrors.setDescription("This object counts the total number of WEP ICV errors observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsCkipReplays_Type = Counter32
_CDot11WidsCkipReplays_Object = MibTableColumn
cDot11WidsCkipReplays = _CDot11WidsCkipReplays_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 12),
    _CDot11WidsCkipReplays_Type()
)
cDot11WidsCkipReplays.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsCkipReplays.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsCkipReplays.setDescription("This object counts the total number of CKIP replay errors observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CDot11WidsCkipCmicErrors_Type = Counter32
_CDot11WidsCkipCmicErrors_Object = MibTableColumn
cDot11WidsCkipCmicErrors = _CDot11WidsCkipCmicErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 1, 2, 1, 1, 13),
    _CDot11WidsCkipCmicErrors_Type()
)
cDot11WidsCkipCmicErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11WidsCkipCmicErrors.setStatus("current")
if mibBuilder.loadTexts:
    cDot11WidsCkipCmicErrors.setDescription("This object counts the total number of CKIP-CMIC errors observed in the data communication between this 802.11 station and the client indicated by cDot11WidsClientMacAddress since the client's association with this 802.11 station at the radio interface identified by ifIndex. ")
_CiscoDot11WidsMIBConform_ObjectIdentity = ObjectIdentity
ciscoDot11WidsMIBConform = _CiscoDot11WidsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 2)
)
_CiscoDot11WidsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDot11WidsMIBCompliances = _CiscoDot11WidsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 2, 1)
)
_CiscoDot11WidsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDot11WidsMIBGroups = _CiscoDot11WidsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 2, 2)
)

# Managed Objects groups

ciscoDot11WidsAuthFailGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 2, 2, 1)
)
ciscoDot11WidsAuthFailGroup.setObjects(
      *(("CISCO-DOT11-WIDS-MIB", "cDot11WidsFloodDetectEnable"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodThreshold"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodInterval"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsBlackListThreshold"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsBlackListDuration"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsFloodMaxEntriesPerIntf"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodTotalCount"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodClientMac"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodClientCount"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodStartTime"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsEapolFloodStopTime"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsBlackListAttemptCount"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsBlackListTime"))
)
if mibBuilder.loadTexts:
    ciscoDot11WidsAuthFailGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11WidsAuthFailGroup.setDescription("This collection of objects provide information about configuration needed on the 802.11 station to detect the EAPOL flood attacks and black-list clients, the general statistics about the detected flood flood attacks and the information about the blacklisted clients. ")

ciscoDot11WidsProtectFailGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 2, 2, 2)
)
ciscoDot11WidsProtectFailGroup.setObjects(
      *(("CISCO-DOT11-WIDS-MIB", "cDot11WidsSelPairWiseCipher"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsTkipIcvErrors"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsTkipLocalMicFailures"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsTkipRemoteMicFailures"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsCcmpReplays"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsCcmpDecryptErrors"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsTkipReplays"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsWepReplays"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsWepIcvErrors"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsCkipReplays"),
        ("CISCO-DOT11-WIDS-MIB", "cDot11WidsCkipCmicErrors"))
)
if mibBuilder.loadTexts:
    ciscoDot11WidsProtectFailGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11WidsProtectFailGroup.setDescription("This collection of objects provide information about the various protection failures observed during the associated clients' data communications with this 802.11 station. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDot11WidsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 456, 2, 1, 1)
)
ciscoDot11WidsMIBCompliance.setObjects(
      *(("CISCO-DOT11-WIDS-MIB", "ciscoDot11WidsAuthFailGroup"),
        ("CISCO-DOT11-WIDS-MIB", "ciscoDot11WidsProtectFailGroup"))
)
if mibBuilder.loadTexts:
    ciscoDot11WidsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11WidsMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoDot11WidsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-WIDS-MIB",
    **{"ciscoDot11WidsMIB": ciscoDot11WidsMIB,
       "ciscoDot11WidsMIBNotifs": ciscoDot11WidsMIBNotifs,
       "ciscoDot11WidsMIBObjects": ciscoDot11WidsMIBObjects,
       "ciscoDot11WidsAuthFailures": ciscoDot11WidsAuthFailures,
       "cDot11WidsFloodDetectEnable": cDot11WidsFloodDetectEnable,
       "cDot11WidsEapolFloodThreshold": cDot11WidsEapolFloodThreshold,
       "cDot11WidsEapolFloodInterval": cDot11WidsEapolFloodInterval,
       "cDot11WidsBlackListThreshold": cDot11WidsBlackListThreshold,
       "cDot11WidsBlackListDuration": cDot11WidsBlackListDuration,
       "cDot11WidsFloodMaxEntriesPerIntf": cDot11WidsFloodMaxEntriesPerIntf,
       "cDot11WidsEapolFloodTable": cDot11WidsEapolFloodTable,
       "cDot11WidsEapolFloodEntry": cDot11WidsEapolFloodEntry,
       "cDot11WidsEapolFloodIndex": cDot11WidsEapolFloodIndex,
       "cDot11WidsEapolFloodClientMac": cDot11WidsEapolFloodClientMac,
       "cDot11WidsEapolFloodClientCount": cDot11WidsEapolFloodClientCount,
       "cDot11WidsEapolFloodStartTime": cDot11WidsEapolFloodStartTime,
       "cDot11WidsEapolFloodStopTime": cDot11WidsEapolFloodStopTime,
       "cDot11WidsEapolFloodTotalCount": cDot11WidsEapolFloodTotalCount,
       "cDot11WidsBlackListTable": cDot11WidsBlackListTable,
       "cDot11WidsBlackListEntry": cDot11WidsBlackListEntry,
       "cDot11WidsBlackListClientMac": cDot11WidsBlackListClientMac,
       "cDot11WidsBlackListAttemptCount": cDot11WidsBlackListAttemptCount,
       "cDot11WidsBlackListTime": cDot11WidsBlackListTime,
       "ciscoDot11WidsProtectFailures": ciscoDot11WidsProtectFailures,
       "cDot11WidsProtectFailClientTable": cDot11WidsProtectFailClientTable,
       "cDot11WidsProtectFailClientEntry": cDot11WidsProtectFailClientEntry,
       "cDot11WidsSsid": cDot11WidsSsid,
       "cDot11WidsClientMacAddress": cDot11WidsClientMacAddress,
       "cDot11WidsSelPairWiseCipher": cDot11WidsSelPairWiseCipher,
       "cDot11WidsTkipIcvErrors": cDot11WidsTkipIcvErrors,
       "cDot11WidsTkipLocalMicFailures": cDot11WidsTkipLocalMicFailures,
       "cDot11WidsTkipRemoteMicFailures": cDot11WidsTkipRemoteMicFailures,
       "cDot11WidsCcmpReplays": cDot11WidsCcmpReplays,
       "cDot11WidsCcmpDecryptErrors": cDot11WidsCcmpDecryptErrors,
       "cDot11WidsTkipReplays": cDot11WidsTkipReplays,
       "cDot11WidsWepReplays": cDot11WidsWepReplays,
       "cDot11WidsWepIcvErrors": cDot11WidsWepIcvErrors,
       "cDot11WidsCkipReplays": cDot11WidsCkipReplays,
       "cDot11WidsCkipCmicErrors": cDot11WidsCkipCmicErrors,
       "ciscoDot11WidsMIBConform": ciscoDot11WidsMIBConform,
       "ciscoDot11WidsMIBCompliances": ciscoDot11WidsMIBCompliances,
       "ciscoDot11WidsMIBCompliance": ciscoDot11WidsMIBCompliance,
       "ciscoDot11WidsMIBGroups": ciscoDot11WidsMIBGroups,
       "ciscoDot11WidsAuthFailGroup": ciscoDot11WidsAuthFailGroup,
       "ciscoDot11WidsProtectFailGroup": ciscoDot11WidsProtectFailGroup}
)
