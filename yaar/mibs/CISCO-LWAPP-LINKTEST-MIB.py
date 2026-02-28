# SNMP MIB module (CISCO-LWAPP-LINKTEST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-LINKTEST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:45:45 2026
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
 RowStatus,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappLinkTestMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516)
)
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIB.setRevisions(
        ("2006-04-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIB.setLastUpdated("200604060000Z")
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central controllers, that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. Link Test is performed to learn the radio link quality between AP and Client. CCX linktest is performed for CCX clients. With CCX linktest radio link can be measured in both direction i.e. AP->Client(downLink) and Client->AP(uplink). When client does not support CCX or CCX linktest fails,ping is done between AP and Client. In ping test, only uplink (client->AP) quality can be measured. The relationship between the controller and the LWAPP APs is depicted as follows. +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and forward all the 802.11 frames to them encapsulated inside LWAPP frames. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Cisco Compatible eXtensions (CCX) Wireless LAN Access Points (APs) manufactured by Cisco Systems have features and capabilities beyond those in related standards (e.g., IEEE 802.11 suite of standards, Wi-Fi recommendations by WECA, 802.1X security suite, etc). A number of features provide higher performance. For example, Cisco AP transmits a specific Information Element, which the clients adapt to for enhanced performance. Similarly, a number of features are implemented by means of proprietary Information Elements, which Cisco clients use in specific ways to carry out tasks above and beyond the standard.Other examples of feature categories are roaming and power saving. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Node and client are used interchangeably. Received Signal Strength Indicator ( RSSI ) A measure of the strength of the signal as observed by the entity that received it, expressed in 'dbm'. Signal-Noise Ratio ( SNR ) A measure of the quality of the signal relative to the strength of noise expressed in 'dB'. REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappLinkTestMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestMIBNotifs = _CiscoLwappLinkTestMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 0)
)
_CiscoLwappLinkTestMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestMIBObjects = _CiscoLwappLinkTestMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1)
)
_CiscoLwappLinkTestConfig_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestConfig = _CiscoLwappLinkTestConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 1)
)


class _CLLtResponder_Type(TruthValue):
    """Custom type cLLtResponder based on TruthValue"""
    defaultValue = 1


_CLLtResponder_Type.__name__ = "TruthValue"
_CLLtResponder_Object = MibScalar
cLLtResponder = _CLLtResponder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 1, 1),
    _CLLtResponder_Type()
)
cLLtResponder.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLLtResponder.setStatus("current")
if mibBuilder.loadTexts:
    cLLtResponder.setDescription("This object is used to control the AP's response to the linktests initiated by the client. When set to 'true', the AP is expected to respond to the linktests performed by the client. The AP won't respond to the linktests initiated by the client, when this object is set to 'false'. ")


class _CLLtPacketSize_Type(Unsigned32):
    """Custom type cLLtPacketSize based on Unsigned32"""
    defaultValue = 50

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1500),
    )


_CLLtPacketSize_Type.__name__ = "Unsigned32"
_CLLtPacketSize_Object = MibScalar
cLLtPacketSize = _CLLtPacketSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 1, 2),
    _CLLtPacketSize_Type()
)
cLLtPacketSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLLtPacketSize.setStatus("current")
if mibBuilder.loadTexts:
    cLLtPacketSize.setDescription("This object indicates the number of bytes to be sent by the AP to the client in one linktest packet. ")


class _CLLtNumberOfPackets_Type(Unsigned32):
    """Custom type cLLtNumberOfPackets based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CLLtNumberOfPackets_Type.__name__ = "Unsigned32"
_CLLtNumberOfPackets_Object = MibScalar
cLLtNumberOfPackets = _CLLtNumberOfPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 1, 3),
    _CLLtNumberOfPackets_Type()
)
cLLtNumberOfPackets.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLLtNumberOfPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLLtNumberOfPackets.setDescription("This object indicates the number of linktest packets sent by the AP to the client. ")


class _CLLtTestPurgeTime_Type(Unsigned32):
    """Custom type cLLtTestPurgeTime based on Unsigned32"""
    defaultValue = 15

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(15, 1800),
    )


_CLLtTestPurgeTime_Type.__name__ = "Unsigned32"
_CLLtTestPurgeTime_Object = MibScalar
cLLtTestPurgeTime = _CLLtTestPurgeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 1, 4),
    _CLLtTestPurgeTime_Type()
)
cLLtTestPurgeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLLtTestPurgeTime.setStatus("current")
if mibBuilder.loadTexts:
    cLLtTestPurgeTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cLLtTestPurgeTime.setDescription("This object indicates the duration for which the results of a particular run of linktest is available in cLLtClientLtResultsTable from the time of completion of that run of linktest. At the expiry of this time after the completion of the linktest, the entries corresponding to the linktest and the corresponding results are removed from cLLtClientLinkTestTable and cLLtClientLtResultsTable respectively. ")
_CiscoLwappLinkTestRun_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestRun = _CiscoLwappLinkTestRun_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2)
)
_CLLtClientLinkTestTable_Object = MibTable
cLLtClientLinkTestTable = _CLLtClientLinkTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cLLtClientLinkTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLinkTestTable.setDescription("This table is used to initiate linktests between an AP and one of its associated clients. CCX linktests are done on clients that support CCX. For all non-CCX clients, ping test is done. Note that ping test is also done when the CCX linktests fail. With CCX LinkTest support, the controller can test the link quality in downstream (direction of traffic from AP to client) direction by issuing LinkTest requests towards the client and let client record in the response packet the RF parameters like received signal strength, signal-to-noise etc., of the received request packet. With ping test only those RF parameters that are seen by the AP are measured. User initiates one run of linktest by adding a row to this table through explicit management action from the network manager. A row is created by specifying cLLtClientLtIndex, cLLtClientLtMacAddress and setting the RowStatus object to 'createAndGo'. This indicates the the request made to start the linktest on the client identified by cLLtClientLtMacAddress. cLLtClientLtIndex identifies the particular instance of the test. The added row is deleted by setting the corresponding instance of the RowStatus object to 'destroy'. In case if the agent finds that the time duration represented by cLLtTestPurgeTime has elapsed since the completion of the linktest, it proceeds to delete the row automatically, if the row exists at that point of time. The results of the linktest identified by cLLtClientLtIndex can be obtained from the queries to cLLtClientLtResultsTable. ")
_CLLtClientLinkTestEntry_Object = MibTableRow
cLLtClientLinkTestEntry = _CLLtClientLinkTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 1, 1)
)
cLLtClientLinkTestEntry.setIndexNames(
    (0, "CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtIndex"),
)
if mibBuilder.loadTexts:
    cLLtClientLinkTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLinkTestEntry.setDescription("Each entry in this table represents one instance of the linktest initiated by the user through a network manager. ")


class _CLLtClientLtIndex_Type(Unsigned32):
    """Custom type cLLtClientLtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CLLtClientLtIndex_Type.__name__ = "Unsigned32"
_CLLtClientLtIndex_Object = MibTableColumn
cLLtClientLtIndex = _CLLtClientLtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 1, 1, 1),
    _CLLtClientLtIndex_Type()
)
cLLtClientLtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLLtClientLtIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtIndex.setDescription("This object uniquely identifies one particular run of the linktest initiated between the client identified by cLLtClientLtMacAddress and the AP it is currently associated with. ")
_CLLtClientLtMacAddress_Type = MacAddress
_CLLtClientLtMacAddress_Object = MibTableColumn
cLLtClientLtMacAddress = _CLLtClientLtMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 1, 1, 2),
    _CLLtClientLtMacAddress_Type()
)
cLLtClientLtMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLLtClientLtMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtMacAddress.setDescription("This object represents the mac address of the client involved in the particular run of linktest. This object must be set to a valid value when setting cLLtClientRowStatus to 'createAndGo' to initiate a run of linktest. ")
_CLLtClientLtRowStatus_Type = RowStatus
_CLLtClientLtRowStatus_Object = MibTableColumn
cLLtClientLtRowStatus = _CLLtClientLtRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 1, 1, 3),
    _CLLtClientLtRowStatus_Type()
)
cLLtClientLtRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLLtClientLtRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtRowStatus.setDescription("This object is the status column used for creating and deleting instances of the columnar objects in this table. ")
_CLLtClientLTResultsTable_Object = MibTable
cLLtClientLTResultsTable = _CLLtClientLTResultsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cLLtClientLTResultsTable.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLTResultsTable.setDescription("This table populates the results of the linktests initiated by the user through the cLLtClientLinkTestTable. This table has a sparse dependent relationship with cLLtClientLinkTestTable. There exists a row in this table corresponding to the row for each row in cLLtClientLinkTestTable identified by cLLtClientLtIndex. A row is added to this table when user, through the network manager, adds a row to cLLtClientLinkTestTable and initiates one run of linktest. A row is deleted by the agent when the corresponding row of cLLtClientLinkTestTable is deleted. The manager is expected to poll cLLtClientLtStatus to check the status of the linktest. Depending on the status read through this object cLLtClientLtStatus, the appropriate columns for CCX or ping tests are read and linktest statistics are gathered. ")
_CLLtClientLTResultsEntry_Object = MibTableRow
cLLtClientLTResultsEntry = _CLLtClientLTResultsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1)
)
cLLtClientLTResultsEntry.setIndexNames(
    (0, "CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtIndex"),
)
if mibBuilder.loadTexts:
    cLLtClientLTResultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLTResultsEntry.setDescription("Each entry in this table represents the results of the linktest identified by cLLtClientLtIndex. ")
_CLLtClientLtPacketsSent_Type = Counter32
_CLLtClientLtPacketsSent_Object = MibTableColumn
cLLtClientLtPacketsSent = _CLLtClientLtPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 1),
    _CLLtClientLtPacketsSent_Type()
)
cLLtClientLtPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtPacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtPacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtPacketsSent.setDescription("The number of packets sent to the target client specified by cLLtClientLtMacAddress by the AP it is associated to. ")
_CLLtClientLtPacketsRx_Type = Counter32
_CLLtClientLtPacketsRx_Object = MibTableColumn
cLLtClientLtPacketsRx = _CLLtClientLtPacketsRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 2),
    _CLLtClientLtPacketsRx_Type()
)
cLLtClientLtPacketsRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtPacketsRx.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtPacketsRx.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtPacketsRx.setDescription("The number of packets sent by the client specified by cLLtClientLtMacAddress to the AP it is associated to. ")
_CLLtClientLtTotalPacketsLost_Type = Counter32
_CLLtClientLtTotalPacketsLost_Object = MibTableColumn
cLLtClientLtTotalPacketsLost = _CLLtClientLtTotalPacketsLost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 3),
    _CLLtClientLtTotalPacketsLost_Type()
)
cLLtClientLtTotalPacketsLost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtTotalPacketsLost.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtTotalPacketsLost.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtTotalPacketsLost.setDescription("The total number of packets lost during the linktest in both the upstream and downstream directions. ")
_CLLtClientLtApToClientPktsLost_Type = Counter32
_CLLtClientLtApToClientPktsLost_Object = MibTableColumn
cLLtClientLtApToClientPktsLost = _CLLtClientLtApToClientPktsLost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 4),
    _CLLtClientLtApToClientPktsLost_Type()
)
cLLtClientLtApToClientPktsLost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtApToClientPktsLost.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtApToClientPktsLost.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtApToClientPktsLost.setDescription("The number of packets lost during the linktest in the downstream (direction of traffic from AP to client) direction. ")
_CLLtClientLtClientToApPktsLost_Type = Counter32
_CLLtClientLtClientToApPktsLost_Object = MibTableColumn
cLLtClientLtClientToApPktsLost = _CLLtClientLtClientToApPktsLost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 5),
    _CLLtClientLtClientToApPktsLost_Type()
)
cLLtClientLtClientToApPktsLost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtClientToApPktsLost.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtClientToApPktsLost.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtClientToApPktsLost.setDescription("The number of packets lost during the linktest in the upstream (direction of traffic from client to AP) direction. ")
_CLLtClientLtMinRoundTripTime_Type = TimeInterval
_CLLtClientLtMinRoundTripTime_Object = MibTableColumn
cLLtClientLtMinRoundTripTime = _CLLtClientLtMinRoundTripTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 6),
    _CLLtClientLtMinRoundTripTime_Type()
)
cLLtClientLtMinRoundTripTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtMinRoundTripTime.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtMinRoundTripTime.setUnits("hundredths-seconds")
if mibBuilder.loadTexts:
    cLLtClientLtMinRoundTripTime.setDescription("The minimum round trip time observed on the linktest packet between the AP and the client. ")
_CLLtClientLtMaxRoundTripTime_Type = TimeInterval
_CLLtClientLtMaxRoundTripTime_Object = MibTableColumn
cLLtClientLtMaxRoundTripTime = _CLLtClientLtMaxRoundTripTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 7),
    _CLLtClientLtMaxRoundTripTime_Type()
)
cLLtClientLtMaxRoundTripTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtMaxRoundTripTime.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtMaxRoundTripTime.setUnits("hundredths-seconds")
if mibBuilder.loadTexts:
    cLLtClientLtMaxRoundTripTime.setDescription("The maximum round trip time observed on the linktest packet between the AP and the client. ")
_CLLtClientLtAvgRoundTripTime_Type = TimeInterval
_CLLtClientLtAvgRoundTripTime_Object = MibTableColumn
cLLtClientLtAvgRoundTripTime = _CLLtClientLtAvgRoundTripTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 8),
    _CLLtClientLtAvgRoundTripTime_Type()
)
cLLtClientLtAvgRoundTripTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtAvgRoundTripTime.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtAvgRoundTripTime.setUnits("hundredths-seconds")
if mibBuilder.loadTexts:
    cLLtClientLtAvgRoundTripTime.setDescription("The average round trip time observed on the linktest packet between the AP and the client. ")
_CLLtClientLtUplinkMinRSSI_Type = Integer32
_CLLtClientLtUplinkMinRSSI_Object = MibTableColumn
cLLtClientLtUplinkMinRSSI = _CLLtClientLtUplinkMinRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 9),
    _CLLtClientLtUplinkMinRSSI_Type()
)
cLLtClientLtUplinkMinRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMinRSSI.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMinRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMinRSSI.setDescription("The minimum RSSI value as observed at the AP. ")
_CLLtClientLtUplinkMaxRSSI_Type = Integer32
_CLLtClientLtUplinkMaxRSSI_Object = MibTableColumn
cLLtClientLtUplinkMaxRSSI = _CLLtClientLtUplinkMaxRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 10),
    _CLLtClientLtUplinkMaxRSSI_Type()
)
cLLtClientLtUplinkMaxRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMaxRSSI.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMaxRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMaxRSSI.setDescription("The maximum RSSI value as observed at the AP. ")
_CLLtClientLtUplinkAvgRSSI_Type = Integer32
_CLLtClientLtUplinkAvgRSSI_Object = MibTableColumn
cLLtClientLtUplinkAvgRSSI = _CLLtClientLtUplinkAvgRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 11),
    _CLLtClientLtUplinkAvgRSSI_Type()
)
cLLtClientLtUplinkAvgRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkAvgRSSI.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkAvgRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkAvgRSSI.setDescription("The average RSSI value as observed at the AP. ")
_CLLtClientLtDownlinkMinRSSI_Type = Integer32
_CLLtClientLtDownlinkMinRSSI_Object = MibTableColumn
cLLtClientLtDownlinkMinRSSI = _CLLtClientLtDownlinkMinRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 12),
    _CLLtClientLtDownlinkMinRSSI_Type()
)
cLLtClientLtDownlinkMinRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMinRSSI.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMinRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMinRSSI.setDescription("The minimum RSSI value as observed at the client. ")
_CLLtClientLtDownlinkMaxRSSI_Type = Integer32
_CLLtClientLtDownlinkMaxRSSI_Object = MibTableColumn
cLLtClientLtDownlinkMaxRSSI = _CLLtClientLtDownlinkMaxRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 13),
    _CLLtClientLtDownlinkMaxRSSI_Type()
)
cLLtClientLtDownlinkMaxRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMaxRSSI.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMaxRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMaxRSSI.setDescription("The maximum RSSI value as observed at the client. ")
_CLLtClientLtDownlinkAvgRSSI_Type = Integer32
_CLLtClientLtDownlinkAvgRSSI_Object = MibTableColumn
cLLtClientLtDownlinkAvgRSSI = _CLLtClientLtDownlinkAvgRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 14),
    _CLLtClientLtDownlinkAvgRSSI_Type()
)
cLLtClientLtDownlinkAvgRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkAvgRSSI.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkAvgRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkAvgRSSI.setDescription("The average RSSI value as observed at the client. ")
_CLLtClientLtUplinkMinSNR_Type = Integer32
_CLLtClientLtUplinkMinSNR_Object = MibTableColumn
cLLtClientLtUplinkMinSNR = _CLLtClientLtUplinkMinSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 15),
    _CLLtClientLtUplinkMinSNR_Type()
)
cLLtClientLtUplinkMinSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMinSNR.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMinSNR.setUnits("dB")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMinSNR.setDescription("The minimum SNR value as observed at the AP. ")
_CLLtClientLtUplinkMaxSNR_Type = Integer32
_CLLtClientLtUplinkMaxSNR_Object = MibTableColumn
cLLtClientLtUplinkMaxSNR = _CLLtClientLtUplinkMaxSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 16),
    _CLLtClientLtUplinkMaxSNR_Type()
)
cLLtClientLtUplinkMaxSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMaxSNR.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMaxSNR.setUnits("dB")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkMaxSNR.setDescription("The maximum SNR value as observed at the AP. ")
_CLLtClientLtUplinkAvgSNR_Type = Integer32
_CLLtClientLtUplinkAvgSNR_Object = MibTableColumn
cLLtClientLtUplinkAvgSNR = _CLLtClientLtUplinkAvgSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 17),
    _CLLtClientLtUplinkAvgSNR_Type()
)
cLLtClientLtUplinkAvgSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkAvgSNR.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkAvgSNR.setUnits("dB")
if mibBuilder.loadTexts:
    cLLtClientLtUplinkAvgSNR.setDescription("The average SNR value as observed at the AP. ")
_CLLtClientLtDownlinkMinSNR_Type = Integer32
_CLLtClientLtDownlinkMinSNR_Object = MibTableColumn
cLLtClientLtDownlinkMinSNR = _CLLtClientLtDownlinkMinSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 18),
    _CLLtClientLtDownlinkMinSNR_Type()
)
cLLtClientLtDownlinkMinSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMinSNR.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMinSNR.setUnits("dB")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMinSNR.setDescription("The minimum SNR value as observed at the client. ")
_CLLtClientLtDownlinkMaxSNR_Type = Integer32
_CLLtClientLtDownlinkMaxSNR_Object = MibTableColumn
cLLtClientLtDownlinkMaxSNR = _CLLtClientLtDownlinkMaxSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 19),
    _CLLtClientLtDownlinkMaxSNR_Type()
)
cLLtClientLtDownlinkMaxSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMaxSNR.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMaxSNR.setUnits("dB")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkMaxSNR.setDescription("The maximum SNR value as observed at the client. ")
_CLLtClientLtDownlinkAvgSNR_Type = Integer32
_CLLtClientLtDownlinkAvgSNR_Object = MibTableColumn
cLLtClientLtDownlinkAvgSNR = _CLLtClientLtDownlinkAvgSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 20),
    _CLLtClientLtDownlinkAvgSNR_Type()
)
cLLtClientLtDownlinkAvgSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkAvgSNR.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkAvgSNR.setUnits("dB")
if mibBuilder.loadTexts:
    cLLtClientLtDownlinkAvgSNR.setDescription("The average SNR value as observed at the client. ")
_CLLtClientLtTotalTxRetriesAP_Type = Counter32
_CLLtClientLtTotalTxRetriesAP_Object = MibTableColumn
cLLtClientLtTotalTxRetriesAP = _CLLtClientLtTotalTxRetriesAP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 21),
    _CLLtClientLtTotalTxRetriesAP_Type()
)
cLLtClientLtTotalTxRetriesAP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtTotalTxRetriesAP.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtTotalTxRetriesAP.setUnits("retries")
if mibBuilder.loadTexts:
    cLLtClientLtTotalTxRetriesAP.setDescription("The total number of linktest packet transmission retries as observed at the AP. ")
_CLLtClientLtMaxTxRetriesAP_Type = Counter32
_CLLtClientLtMaxTxRetriesAP_Object = MibTableColumn
cLLtClientLtMaxTxRetriesAP = _CLLtClientLtMaxTxRetriesAP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 22),
    _CLLtClientLtMaxTxRetriesAP_Type()
)
cLLtClientLtMaxTxRetriesAP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtMaxTxRetriesAP.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtMaxTxRetriesAP.setUnits("retries")
if mibBuilder.loadTexts:
    cLLtClientLtMaxTxRetriesAP.setDescription("The maximum number of linktest packet transmission retries observed at the AP. ")
_CLLtClientLtTotalTxRetriesClient_Type = Counter32
_CLLtClientLtTotalTxRetriesClient_Object = MibTableColumn
cLLtClientLtTotalTxRetriesClient = _CLLtClientLtTotalTxRetriesClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 23),
    _CLLtClientLtTotalTxRetriesClient_Type()
)
cLLtClientLtTotalTxRetriesClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtTotalTxRetriesClient.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtTotalTxRetriesClient.setUnits("retries")
if mibBuilder.loadTexts:
    cLLtClientLtTotalTxRetriesClient.setDescription("The total number of linktest packet transmission retries at the client. ")
_CLLtClientLtMaxTxRetriesClient_Type = Counter32
_CLLtClientLtMaxTxRetriesClient_Object = MibTableColumn
cLLtClientLtMaxTxRetriesClient = _CLLtClientLtMaxTxRetriesClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 24),
    _CLLtClientLtMaxTxRetriesClient_Type()
)
cLLtClientLtMaxTxRetriesClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtMaxTxRetriesClient.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtMaxTxRetriesClient.setUnits("retries")
if mibBuilder.loadTexts:
    cLLtClientLtMaxTxRetriesClient.setDescription("The maximum number of linktest packet transmission retries observed at the client. ")


class _CLLtClientLtStatus_Type(Integer32):
    """Custom type cLLtClientLtStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("cLLtClientLtStatusFailed", 0),
          ("cLLtClientLtStatusCcxInProgress", 1),
          ("cLLtClientLtStatusPngInProgress", 2),
          ("cLLtClientLtStatusPingSuccess", 3),
          ("cLLtClientLtStatusCcxLtSuccess", 4))
    )


_CLLtClientLtStatus_Type.__name__ = "Integer32"
_CLLtClientLtStatus_Object = MibTableColumn
cLLtClientLtStatus = _CLLtClientLtStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 2, 2, 1, 25),
    _CLLtClientLtStatus_Type()
)
cLLtClientLtStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtStatus.setDescription("This object indicates the status of the linktest this particular entry corresponds to. The semantics as follows. 'cLLtClientLtStatusFailed' - This value indicates that this particular linktest has failed. 'cLLtClientLtCcxStatusInProgress' - This value indicates that the CCX linktest is in progress. 'cLLtClientLtPngStatusInProgress' - This value indicates that the Ping-based linktest is in progress. 'cLLtClientLtStatusPingSuccess' - This value indicates that ping-based linktest between AP and client has succeeded. Only the following columns of this table should be considered for collecting data from the ping responses. cLLtClientLtPacketsSent, cLLtClientLtPacketsRx, cLLtClientLtUplinkAvgRSSI, cLLtClientLtUplinkAvgSNR cLLtClientLtStatusCcxLtSuccess - This value indicates that CCX linktest done to test the link between the client and the AP is successful. All the columns of this table are applicable and valid for collecting data from the CCX responses. ")
_CiscoLwappLinkTestStatus_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestStatus = _CiscoLwappLinkTestStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 3)
)
_CLLtClientLtDataRateTable_Object = MibTable
cLLtClientLtDataRateTable = _CLLtClientLtDataRateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cLLtClientLtDataRateTable.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDataRateTable.setDescription("This table provides the results of CCX Link tests classified on different data rates between AP and clients. A row is added to this table automatically by the agent corresponding to one linktest identified by cLLtClientLtIndex and deleted when the corresponding row in cLLtClientLinkTestTable is deleted. ")
_CLLtClientLtDataRateEntry_Object = MibTableRow
cLLtClientLtDataRateEntry = _CLLtClientLtDataRateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 3, 1, 1)
)
cLLtClientLtDataRateEntry.setIndexNames(
    (0, "CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtIndex"),
    (0, "CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDataRate"),
)
if mibBuilder.loadTexts:
    cLLtClientLtDataRateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDataRateEntry.setDescription("Each entry represents a conceptual row and populates the number of packets sent in the linktest identified by cLLtClientLtIndex. The statistics of the linktest are classified based on the respective data rates identified by cLLtClientLtDataRate. ")


class _CLLtClientLtDataRate_Type(OctetString):
    """Custom type cLLtClientLtDataRate based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CLLtClientLtDataRate_Type.__name__ = "OctetString"
_CLLtClientLtDataRate_Object = MibTableColumn
cLLtClientLtDataRate = _CLLtClientLtDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 3, 1, 1, 1),
    _CLLtClientLtDataRate_Type()
)
cLLtClientLtDataRate.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLLtClientLtDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtDataRate.setDescription("This object identifies the rate at which packets are transmitted. The rates are defined in Mbps with the following being the possible values. Rates - 1,2,5.5,6,9,11,12,18,24,36,48,54,108. ")
_CLLtClientLtRateDownlinkPktsSent_Type = Counter32
_CLLtClientLtRateDownlinkPktsSent_Object = MibTableColumn
cLLtClientLtRateDownlinkPktsSent = _CLLtClientLtRateDownlinkPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 3, 1, 1, 2),
    _CLLtClientLtRateDownlinkPktsSent_Type()
)
cLLtClientLtRateDownlinkPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtRateDownlinkPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtRateDownlinkPktsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtRateDownlinkPktsSent.setDescription("The number of packets sent by the AP at the rate identified by cLLtClientLtDataRate. ")
_CLLtClientLtRateUplinkPktsSent_Type = Counter32
_CLLtClientLtRateUplinkPktsSent_Object = MibTableColumn
cLLtClientLtRateUplinkPktsSent = _CLLtClientLtRateUplinkPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 1, 3, 1, 1, 3),
    _CLLtClientLtRateUplinkPktsSent_Type()
)
cLLtClientLtRateUplinkPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLLtClientLtRateUplinkPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    cLLtClientLtRateUplinkPktsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cLLtClientLtRateUplinkPktsSent.setDescription("The number of packets sent by the client at the rate identified by cLLtClientLtDataRate. ")
_CiscoLwappLinkTestMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestMIBConform = _CiscoLwappLinkTestMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2)
)
_CiscoLwappLinkTestMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestMIBCompliances = _CiscoLwappLinkTestMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2, 1)
)
_CiscoLwappLinkTestMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappLinkTestMIBGroups = _CiscoLwappLinkTestMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2, 2)
)

# Managed Objects groups

cLLinkTestConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2, 2, 1)
)
cLLinkTestConfigGroup.setObjects(
      *(("CISCO-LWAPP-LINKTEST-MIB", "cLLtResponder"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtPacketSize"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtNumberOfPackets"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtTestPurgeTime"))
)
if mibBuilder.loadTexts:
    cLLinkTestConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLLinkTestConfigGroup.setDescription("This collection of objects represent the linktest parameters for use during the various of the tests. ")

cLLinkTestRunsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2, 2, 2)
)
cLLinkTestRunsGroup.setObjects(
      *(("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtMacAddress"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtPacketsSent"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtPacketsRx"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtTotalPacketsLost"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtApToClientPktsLost"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtClientToApPktsLost"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtMinRoundTripTime"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtMaxRoundTripTime"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtAvgRoundTripTime"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtUplinkMinRSSI"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtUplinkMaxRSSI"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtUplinkAvgRSSI"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDownlinkMinRSSI"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDownlinkMaxRSSI"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDownlinkAvgRSSI"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtUplinkMinSNR"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtUplinkMaxSNR"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtUplinkAvgSNR"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDownlinkMinSNR"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDownlinkMaxSNR"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtDownlinkAvgSNR"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtTotalTxRetriesAP"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtMaxTxRetriesAP"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtTotalTxRetriesClient"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtMaxTxRetriesClient"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtStatus"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtRowStatus"))
)
if mibBuilder.loadTexts:
    cLLinkTestRunsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLLinkTestRunsGroup.setDescription("This collection of objects is used to initiate linktests and retrieve the results of the respective runs of the tests. ")

cLLinkTestStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2, 2, 3)
)
cLLinkTestStatusGroup.setObjects(
      *(("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtRateDownlinkPktsSent"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLtClientLtRateUplinkPktsSent"))
)
if mibBuilder.loadTexts:
    cLLinkTestStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLLinkTestStatusGroup.setDescription("This collection of objects provide information about the linktest results. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappLinkTestMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 516, 2, 1, 1)
)
ciscoLwappLinkTestMIBCompliance.setObjects(
      *(("CISCO-LWAPP-LINKTEST-MIB", "cLLinkTestConfigGroup"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLinkTestRunsGroup"),
        ("CISCO-LWAPP-LINKTEST-MIB", "cLLinkTestStatusGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappLinkTestMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappLinkTestMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-LINKTEST-MIB",
    **{"ciscoLwappLinkTestMIB": ciscoLwappLinkTestMIB,
       "ciscoLwappLinkTestMIBNotifs": ciscoLwappLinkTestMIBNotifs,
       "ciscoLwappLinkTestMIBObjects": ciscoLwappLinkTestMIBObjects,
       "ciscoLwappLinkTestConfig": ciscoLwappLinkTestConfig,
       "cLLtResponder": cLLtResponder,
       "cLLtPacketSize": cLLtPacketSize,
       "cLLtNumberOfPackets": cLLtNumberOfPackets,
       "cLLtTestPurgeTime": cLLtTestPurgeTime,
       "ciscoLwappLinkTestRun": ciscoLwappLinkTestRun,
       "cLLtClientLinkTestTable": cLLtClientLinkTestTable,
       "cLLtClientLinkTestEntry": cLLtClientLinkTestEntry,
       "cLLtClientLtIndex": cLLtClientLtIndex,
       "cLLtClientLtMacAddress": cLLtClientLtMacAddress,
       "cLLtClientLtRowStatus": cLLtClientLtRowStatus,
       "cLLtClientLTResultsTable": cLLtClientLTResultsTable,
       "cLLtClientLTResultsEntry": cLLtClientLTResultsEntry,
       "cLLtClientLtPacketsSent": cLLtClientLtPacketsSent,
       "cLLtClientLtPacketsRx": cLLtClientLtPacketsRx,
       "cLLtClientLtTotalPacketsLost": cLLtClientLtTotalPacketsLost,
       "cLLtClientLtApToClientPktsLost": cLLtClientLtApToClientPktsLost,
       "cLLtClientLtClientToApPktsLost": cLLtClientLtClientToApPktsLost,
       "cLLtClientLtMinRoundTripTime": cLLtClientLtMinRoundTripTime,
       "cLLtClientLtMaxRoundTripTime": cLLtClientLtMaxRoundTripTime,
       "cLLtClientLtAvgRoundTripTime": cLLtClientLtAvgRoundTripTime,
       "cLLtClientLtUplinkMinRSSI": cLLtClientLtUplinkMinRSSI,
       "cLLtClientLtUplinkMaxRSSI": cLLtClientLtUplinkMaxRSSI,
       "cLLtClientLtUplinkAvgRSSI": cLLtClientLtUplinkAvgRSSI,
       "cLLtClientLtDownlinkMinRSSI": cLLtClientLtDownlinkMinRSSI,
       "cLLtClientLtDownlinkMaxRSSI": cLLtClientLtDownlinkMaxRSSI,
       "cLLtClientLtDownlinkAvgRSSI": cLLtClientLtDownlinkAvgRSSI,
       "cLLtClientLtUplinkMinSNR": cLLtClientLtUplinkMinSNR,
       "cLLtClientLtUplinkMaxSNR": cLLtClientLtUplinkMaxSNR,
       "cLLtClientLtUplinkAvgSNR": cLLtClientLtUplinkAvgSNR,
       "cLLtClientLtDownlinkMinSNR": cLLtClientLtDownlinkMinSNR,
       "cLLtClientLtDownlinkMaxSNR": cLLtClientLtDownlinkMaxSNR,
       "cLLtClientLtDownlinkAvgSNR": cLLtClientLtDownlinkAvgSNR,
       "cLLtClientLtTotalTxRetriesAP": cLLtClientLtTotalTxRetriesAP,
       "cLLtClientLtMaxTxRetriesAP": cLLtClientLtMaxTxRetriesAP,
       "cLLtClientLtTotalTxRetriesClient": cLLtClientLtTotalTxRetriesClient,
       "cLLtClientLtMaxTxRetriesClient": cLLtClientLtMaxTxRetriesClient,
       "cLLtClientLtStatus": cLLtClientLtStatus,
       "ciscoLwappLinkTestStatus": ciscoLwappLinkTestStatus,
       "cLLtClientLtDataRateTable": cLLtClientLtDataRateTable,
       "cLLtClientLtDataRateEntry": cLLtClientLtDataRateEntry,
       "cLLtClientLtDataRate": cLLtClientLtDataRate,
       "cLLtClientLtRateDownlinkPktsSent": cLLtClientLtRateDownlinkPktsSent,
       "cLLtClientLtRateUplinkPktsSent": cLLtClientLtRateUplinkPktsSent,
       "ciscoLwappLinkTestMIBConform": ciscoLwappLinkTestMIBConform,
       "ciscoLwappLinkTestMIBCompliances": ciscoLwappLinkTestMIBCompliances,
       "ciscoLwappLinkTestMIBCompliance": ciscoLwappLinkTestMIBCompliance,
       "ciscoLwappLinkTestMIBGroups": ciscoLwappLinkTestMIBGroups,
       "cLLinkTestConfigGroup": cLLinkTestConfigGroup,
       "cLLinkTestRunsGroup": cLLinkTestRunsGroup,
       "cLLinkTestStatusGroup": cLLinkTestStatusGroup}
)
