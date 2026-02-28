# SNMP MIB module (CISCO-LWAPP-MESH-LINKTEST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-MESH-LINKTEST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:46:02 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoLwappMeshLinkTestMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606)
)
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIB.setRevisions(
        ("2010-09-30 00:00",
         "2007-02-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIB.setLastUpdated("201009300000Z")
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol (LWAPP) tunnel from Light-weight Access Points. Link Test is performed to learn the backhaul link quality between two neighboring mesh nodes. The deployment of the controller (referred to as CC in the diagram), mesh nodes (RAP and MAP) LWAPP APs, client(MS) and NMS appear as follows. +.......+ +.......+ + + + + + NMS + + NMS + + + + + +.......+ +.......+ . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + RAP + + RAP + + RAP + + RAP + + RAP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MAP + + MS + + MAP + + MAP + + MAP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . .. . . . . .. . . . . .. . . . . . . +......+ +......+ +......+ +......+. +......+ + + + + + + + + + + + MAP + + MAP + + MAP + + MAP + + MS + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters to the LWAPP APs. The APs encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity is also referred to as 'controller'. Mobile Station ( MS ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Station and client are used interchangeably. Network Management System ( NMS ) The station from which the administrator manages the wired and wireless networks. Mesh Node A mesh node is defined as a physical or logical entity in the mesh network participating in forming the mesh backhaul. There are two types of mesh nodes supported in Cisco mesh network:RAP and MAP. Root AP (RAP) The AP forming the bridge between a wired and a mesh network with an Ethernet interface to the wired network and a 802.11 radio interface to the mesh network Mesh AP (MAP). The AP extending wireless coverage similar to a repeater in a mesh network and consists of a 802.11 uplink and a 802.11 downlink. On a single-radio backhaul, both uplink and downlink exist on the same radio and are logical links only. On a multi-radio backhaul, they may exist on different radios. Mesh Network Network starting with the wireless backhaul downlink of the RAP and all the entities below except any attached network to the Ethernet link of MAPs. A mesh network below a single RAP is also referred to as a 'Mesh Sector'.A mesh network consists of mesh nodes. A single mesh network is always augmented to a single wired network. Mesh Link A logical 802.11 link between two mesh nodes. A single link is point-to-point. All point-to-multipoint links are considered as multiple mesh links. Often referred to as mesh backhaul link. Mesh Backhaul A Mesh backhaul consists of mesh nodes and mesh links terminating at a RAP. This necessarily creates a one- to-one relationship between a 'mesh network', 'mesh sector' and a 'mesh backhaul' where these terms can be used interchangeably. SNR Signal to Noise ratio on the 802.11 radio. RSSI Received Signal Strength Indication (RSSI), the IEEE 802.11 standard defines a mechanism by which RF energy is to be measured by the circuitry on a wireless NIC. Its value is measured in dBm and ranges from -128 to 0. Bridged network The bridged network is defined as the network(s) attached to the Ethernet port of any MAP. There can be multiple such networks attached to a single mesh network. Mesh Node Roaming A mesh node may change its parent mesh node naturally when the RF/network condition changes.Child Mesh node will re-associate and re-authenticate to new parent mesh node. Mesh Security supports two types of mesh node roaming: Intra-controller roaming: LWAPP session remains and no LWAPP session roam is necessary Inter-controller roaming: LWAPP session is lost and LWAPP session roam may be necessary REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappMeshLinkTestMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestMIBNotifs = _CiscoLwappMeshLinkTestMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 0)
)
_CiscoLwappMeshLinkTestMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestMIBObjects = _CiscoLwappMeshLinkTestMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1)
)
_CiscoLwappMeshLinkTestConfig_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestConfig = _CiscoLwappMeshLinkTestConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 1)
)


class _ClMeshLtPurgeTime_Type(Unsigned32):
    """Custom type clMeshLtPurgeTime based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(15, 1800),
    )


_ClMeshLtPurgeTime_Type.__name__ = "Unsigned32"
_ClMeshLtPurgeTime_Object = MibScalar
clMeshLtPurgeTime = _ClMeshLtPurgeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 1, 1),
    _ClMeshLtPurgeTime_Type()
)
clMeshLtPurgeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clMeshLtPurgeTime.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtPurgeTime.setUnits("seconds")
if mibBuilder.loadTexts:
    clMeshLtPurgeTime.setDescription("This object indicates the duration for which the results of a particular run of linktest is available in clMeshLtResultsTable from the time of completion of that run of linktest. At the expiry of this time, after the completion of the linktest, the entries corresponding to the linktest and the corresponding results are removed from clMeshLtTable and clMeshLtResultsTable respectively.")
_CiscoLwappMeshLinkTestRun_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestRun = _CiscoLwappMeshLinkTestRun_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2)
)
_ClMeshLtTable_Object = MibTable
clMeshLtTable = _ClMeshLtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1)
)
if mibBuilder.loadTexts:
    clMeshLtTable.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtTable.setDescription("This table is used to initiate linktests between two neighbor mesh node AP. With LinkTest support, the controller can test the backhaul link. User initiates one run of linktest by adding a row to this table through explicit management action from the network manager. A row is created by specifying clMeshLtIndex, clMeshLtSrcMacAddress and clMeshLtDestMacAddress setting the RowStatus object to 'createAndGo'. This indicates the the request made to start the linktest between two mesh nodes. The added row is deleted by setting the corresponding instance of the RowStatus object to 'destroy'. In case if the agent finds that the time duration represented by clMeshLtPurgeTime has elapsed since the completion of the linktest, it proceeds to delete the row automatically, if the row exists at that point of time. The results of the linktest identified by clMeshLtIndex can be obtained from the queries to clMeshLtResultsTable.")
_ClMeshLtEntry_Object = MibTableRow
clMeshLtEntry = _ClMeshLtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1)
)
clMeshLtEntry.setIndexNames(
    (0, "CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtIndex"),
)
if mibBuilder.loadTexts:
    clMeshLtEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtEntry.setDescription("Each entry in this table represents one instance of the linktest initiated by the user through a network manager.")


class _ClMeshLtIndex_Type(Unsigned32):
    """Custom type clMeshLtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_ClMeshLtIndex_Type.__name__ = "Unsigned32"
_ClMeshLtIndex_Object = MibTableColumn
clMeshLtIndex = _ClMeshLtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 1),
    _ClMeshLtIndex_Type()
)
clMeshLtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clMeshLtIndex.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtIndex.setDescription("This object uniquely identifies one particular run of the linktest initiated between the two mesh node neighbors identified by clMeshLtSrcMacAddress and clMeshLtDestMacAddress.")
_ClMeshLtSrcMacAddress_Type = MacAddress
_ClMeshLtSrcMacAddress_Object = MibTableColumn
clMeshLtSrcMacAddress = _ClMeshLtSrcMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 2),
    _ClMeshLtSrcMacAddress_Type()
)
clMeshLtSrcMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtSrcMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtSrcMacAddress.setDescription("This object represents the source mac address of AP which initiates the link test to 'clMeshLtDestMacAddress' involved in the particular run of linktest. This object must be set to a valid value when setting clMeshLtRowStatus to 'createAndGo' to initiate a run of linktest.")
_ClMeshLtDestMacAddress_Type = MacAddress
_ClMeshLtDestMacAddress_Object = MibTableColumn
clMeshLtDestMacAddress = _ClMeshLtDestMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 3),
    _ClMeshLtDestMacAddress_Type()
)
clMeshLtDestMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtDestMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtDestMacAddress.setDescription("This object represents the destination mac address of AP involved in the particular run of linktest. This object must be set to a valid value when setting clMeshLtRowStatus to 'createAndGo' to initiate a run of linktest.")
_ClMeshLtDataRate_Type = Unsigned32
_ClMeshLtDataRate_Object = MibTableColumn
clMeshLtDataRate = _ClMeshLtDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 4),
    _ClMeshLtDataRate_Type()
)
clMeshLtDataRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtDataRate.setStatus("deprecated")
if mibBuilder.loadTexts:
    clMeshLtDataRate.setUnits("Mbps")
if mibBuilder.loadTexts:
    clMeshLtDataRate.setDescription("This object represents the data rate on backhaul link at which link test will be performed. Depending on the backhaul radio type, data rate will vary. if the backhaul radio is 802.11a, data rates can be one of the following possible values. Rates - 6,9,11,12,18,24,36,48,54,108 Mbps. If backhaul link is 802.11b then data rate can be 1,2,5.5,6,9,11 If backhaul link is 802.11g 1,2,5.5,6,9,11,12,18,24,36,48,54,108. This object must be set to a valid value when setting clMeshLtRowStatus to 'createAndGo' to initiate a run of linktest. This object is deprecated and superceded by clMeshLtDataRateValue object.")


class _ClMeshLtPktsPerSec_Type(Unsigned32):
    """Custom type clMeshLtPktsPerSec based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3000),
    )


_ClMeshLtPktsPerSec_Type.__name__ = "Unsigned32"
_ClMeshLtPktsPerSec_Object = MibTableColumn
clMeshLtPktsPerSec = _ClMeshLtPktsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 5),
    _ClMeshLtPktsPerSec_Type()
)
clMeshLtPktsPerSec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtPktsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtPktsPerSec.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtPktsPerSec.setDescription("This object represents the number of packets to be sent per sec during link test.")


class _ClMeshLtPktSize_Type(Unsigned32):
    """Custom type clMeshLtPktSize based on Unsigned32"""
    defaultValue = 1500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1500),
    )


_ClMeshLtPktSize_Type.__name__ = "Unsigned32"
_ClMeshLtPktSize_Object = MibTableColumn
clMeshLtPktSize = _ClMeshLtPktSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 6),
    _ClMeshLtPktSize_Type()
)
clMeshLtPktSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtPktSize.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtPktSize.setUnits("bytes")
if mibBuilder.loadTexts:
    clMeshLtPktSize.setDescription("This object represents the size of packets to be sent during link test.")


class _ClMeshLtDuration_Type(Unsigned32):
    """Custom type clMeshLtDuration based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(15, 60),
    )


_ClMeshLtDuration_Type.__name__ = "Unsigned32"
_ClMeshLtDuration_Object = MibTableColumn
clMeshLtDuration = _ClMeshLtDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 7),
    _ClMeshLtDuration_Type()
)
clMeshLtDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtDuration.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    clMeshLtDuration.setDescription("This object represents the duration, in seconds, of link test to be performed.")
_ClMeshLtRowStatus_Type = RowStatus
_ClMeshLtRowStatus_Object = MibTableColumn
clMeshLtRowStatus = _ClMeshLtRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 8),
    _ClMeshLtRowStatus_Type()
)
clMeshLtRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRowStatus.setDescription("This object is the status column used for creating and deleting instances of the columnar objects in this table.")


class _ClMeshLtDataRateValue_Type(Integer32):
    """Custom type clMeshLtDataRateValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29)
        )
    )
    namedValues = NamedValues(
        *(("mbps1", 1),
          ("mbps2", 2),
          ("mbps5point5", 3),
          ("mbps6", 4),
          ("mbps9", 5),
          ("mbps11", 6),
          ("mbps12", 7),
          ("mbps18", 8),
          ("mbps24", 9),
          ("mbps36", 10),
          ("mbps48", 11),
          ("mbps54", 12),
          ("mbps108", 13),
          ("htMcs0", 14),
          ("htMcs1", 15),
          ("htMcs2", 16),
          ("htMcs3", 17),
          ("htMcs4", 18),
          ("htMcs5", 19),
          ("htMcs6", 20),
          ("htMcs7", 21),
          ("htMcs8", 22),
          ("htMcs9", 23),
          ("htMcs10", 24),
          ("htMcs11", 25),
          ("htMcs12", 26),
          ("htMcs13", 27),
          ("htMcs14", 28),
          ("htMcs15", 29))
    )


_ClMeshLtDataRateValue_Type.__name__ = "Integer32"
_ClMeshLtDataRateValue_Object = MibTableColumn
clMeshLtDataRateValue = _ClMeshLtDataRateValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 2, 1, 1, 9),
    _ClMeshLtDataRateValue_Type()
)
clMeshLtDataRateValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clMeshLtDataRateValue.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtDataRateValue.setDescription("This object represents the data rate on backhaul link at which link test will be performed. Depending on the backhaul radio type, data rate will vary. If the value of clMeshNodeBackhaul object is 'dot11a', data rates can be one of the following possible values. mbps6(4) mbps9(5) mbps12(7) mbps18(8) mbps24(9) mbps36(10) mbps48(11) mbps54(12) mbps108(13) Additionally following data rates are supported if 802.11a supports 11n. htMcs0(14) htMcs1(15) htMcs2(16) htMcs3(17) htMcs4(18) htMcs5(19) htMcs6(20) htMcs7(21) htMcs8(22) htMcs9(23) htMcs10(24) htMcs11(25) htMcs12(26) htMcs13(27) htMcs14(28) htMcs15(29) If the value of clMeshNodeBackhaul object is 'dot11b', then data rate can be one of the following possible values. mbps1(1) mbps2(2) mbps5point5(3) mbps6(4) mbps9(5) mbps11(6) If the value of clMeshNodeBackhaul object is 'dot11g', then data rate can be one of the following possible values. mbps1(1) mbps2(2) mbps5point5(3) mbps6(4) mbps9(5) mbps11(6) mbps12(7) mbps18(8) mbps24(9) mbps36(10) mbps48(11) mbps54(12) mbps108(13) This object cannot be modified when the value of clMeshLtRowStatus object in the same row is 'active'.")
_CiscoLwappMeshLinkTestStatus_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestStatus = _CiscoLwappMeshLinkTestStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3)
)
_ClMeshLtResultsTable_Object = MibTable
clMeshLtResultsTable = _ClMeshLtResultsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1)
)
if mibBuilder.loadTexts:
    clMeshLtResultsTable.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtResultsTable.setDescription("This table populates the results of the mesh linktests initiated by the user through the clMeshLtTable. This table has a sparse dependent relationship with clMeshLtEntry. There exists a row in this table corresponding to each row in clMeshLtEntry identified by clMeshLtIndex. A row is added to this table when user, through the network manager, adds a row to clMeshLtEntry and initiates one run of linktest. A row can be deleted by the agent when the corresponding row of clMeshLtEntry is deleted or it will get deleted when the clMeshLtPurgeTime expires. The manager is expected to poll clMeshLtStatus to check the status of the linktest.")
_ClMeshLtResultsEntry_Object = MibTableRow
clMeshLtResultsEntry = _ClMeshLtResultsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1)
)
clMeshLtResultsEntry.setIndexNames(
    (0, "CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtIndex"),
)
if mibBuilder.loadTexts:
    clMeshLtResultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtResultsEntry.setDescription("Each entry in this table represents the results of the linktest identified by clMeshLtIndex.")
_ClMeshLtTxPkts_Type = Counter32
_ClMeshLtTxPkts_Object = MibTableColumn
clMeshLtTxPkts = _ClMeshLtTxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 1),
    _ClMeshLtTxPkts_Type()
)
clMeshLtTxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtTxPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtTxPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtTxPkts.setDescription("The total number of packets sent to the destination mesh node specified by clMeshLtDestMacAddress from AP specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxPkts_Type = Counter32
_ClMeshLtRxPkts_Object = MibTableColumn
clMeshLtRxPkts = _ClMeshLtRxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 2),
    _ClMeshLtRxPkts_Type()
)
clMeshLtRxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxPkts.setDescription("The total number of packets received by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxGoodPkts_Type = Counter32
_ClMeshLtRxGoodPkts_Object = MibTableColumn
clMeshLtRxGoodPkts = _ClMeshLtRxGoodPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 3),
    _ClMeshLtRxGoodPkts_Type()
)
clMeshLtRxGoodPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxGoodPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxGoodPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxGoodPkts.setDescription("The total number of packets received without any errors by mesh node specified by clMeshLtDestMacAddress from mesh node AP specified by clMeshLtSrcMacAddress .")
_ClMeshLtRxDupPkts_Type = Counter32
_ClMeshLtRxDupPkts_Object = MibTableColumn
clMeshLtRxDupPkts = _ClMeshLtRxDupPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 4),
    _ClMeshLtRxDupPkts_Type()
)
clMeshLtRxDupPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxDupPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxDupPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxDupPkts.setDescription("The total number of packets received with same sequence number by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxShortPkts_Type = Counter32
_ClMeshLtRxShortPkts_Object = MibTableColumn
clMeshLtRxShortPkts = _ClMeshLtRxShortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 5),
    _ClMeshLtRxShortPkts_Type()
)
clMeshLtRxShortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxShortPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxShortPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxShortPkts.setDescription("The total number of packets received that were shorter than the 802.11 frame size by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxBigPkts_Type = Counter32
_ClMeshLtRxBigPkts_Object = MibTableColumn
clMeshLtRxBigPkts = _ClMeshLtRxBigPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 6),
    _ClMeshLtRxBigPkts_Type()
)
clMeshLtRxBigPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxBigPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxBigPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxBigPkts.setDescription("The total number of packets received that were larger than the 802.11 frame size by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxPhyErrPkts_Type = Counter32
_ClMeshLtRxPhyErrPkts_Object = MibTableColumn
clMeshLtRxPhyErrPkts = _ClMeshLtRxPhyErrPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 7),
    _ClMeshLtRxPhyErrPkts_Type()
)
clMeshLtRxPhyErrPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxPhyErrPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxPhyErrPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxPhyErrPkts.setDescription("The total number of packets with error detected at physical layer received by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxCRCErrPkts_Type = Counter32
_ClMeshLtRxCRCErrPkts_Object = MibTableColumn
clMeshLtRxCRCErrPkts = _ClMeshLtRxCRCErrPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 8),
    _ClMeshLtRxCRCErrPkts_Type()
)
clMeshLtRxCRCErrPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxCRCErrPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxCRCErrPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxCRCErrPkts.setDescription("The total number of packets with CRC error received by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxSeqErrPkts_Type = Counter32
_ClMeshLtRxSeqErrPkts_Object = MibTableColumn
clMeshLtRxSeqErrPkts = _ClMeshLtRxSeqErrPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 9),
    _ClMeshLtRxSeqErrPkts_Type()
)
clMeshLtRxSeqErrPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxSeqErrPkts.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxSeqErrPkts.setUnits("packets")
if mibBuilder.loadTexts:
    clMeshLtRxSeqErrPkts.setDescription("The total number of packets that were received with sequence number out of order by mesh node specified by clMeshLtDestMacAddress from mesh node specified by clMeshLtSrcMacAddress.")
_ClMeshLtRxAvgSNR_Type = Integer32
_ClMeshLtRxAvgSNR_Object = MibTableColumn
clMeshLtRxAvgSNR = _ClMeshLtRxAvgSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 10),
    _ClMeshLtRxAvgSNR_Type()
)
clMeshLtRxAvgSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxAvgSNR.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxAvgSNR.setUnits("dB")
if mibBuilder.loadTexts:
    clMeshLtRxAvgSNR.setDescription("The average SNR value observed at the mesh node specified by clMeshLtDestMacAddress.")
_ClMeshLtRxHighestSNR_Type = Integer32
_ClMeshLtRxHighestSNR_Object = MibTableColumn
clMeshLtRxHighestSNR = _ClMeshLtRxHighestSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 11),
    _ClMeshLtRxHighestSNR_Type()
)
clMeshLtRxHighestSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxHighestSNR.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxHighestSNR.setUnits("dB")
if mibBuilder.loadTexts:
    clMeshLtRxHighestSNR.setDescription("The highest SNR value observed at the mesh node specified by clMeshLtDestMacAddress.")
_ClMeshLtRxLowestSNR_Type = Integer32
_ClMeshLtRxLowestSNR_Object = MibTableColumn
clMeshLtRxLowestSNR = _ClMeshLtRxLowestSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 12),
    _ClMeshLtRxLowestSNR_Type()
)
clMeshLtRxLowestSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxLowestSNR.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxLowestSNR.setUnits("dB")
if mibBuilder.loadTexts:
    clMeshLtRxLowestSNR.setDescription("The lowest SNR value observed at the mesh node specified by clMeshLtDestMacAddress.")
_ClMeshLtRxAvgNoiseFloor_Type = Integer32
_ClMeshLtRxAvgNoiseFloor_Object = MibTableColumn
clMeshLtRxAvgNoiseFloor = _ClMeshLtRxAvgNoiseFloor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 13),
    _ClMeshLtRxAvgNoiseFloor_Type()
)
clMeshLtRxAvgNoiseFloor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxAvgNoiseFloor.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxAvgNoiseFloor.setUnits("dB")
if mibBuilder.loadTexts:
    clMeshLtRxAvgNoiseFloor.setDescription("The average noise floor value observed at the mesh node specified by clMeshLtDestMacAddress. The noise floor is the measure of the signal created from the sum of all the noise sources and unwanted signals within a measurement system.")
_ClMeshLtRxHighestNoiseFloor_Type = Integer32
_ClMeshLtRxHighestNoiseFloor_Object = MibTableColumn
clMeshLtRxHighestNoiseFloor = _ClMeshLtRxHighestNoiseFloor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 14),
    _ClMeshLtRxHighestNoiseFloor_Type()
)
clMeshLtRxHighestNoiseFloor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxHighestNoiseFloor.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxHighestNoiseFloor.setUnits("dB")
if mibBuilder.loadTexts:
    clMeshLtRxHighestNoiseFloor.setDescription("The highest Noise Floor value observed at the mesh node specified by clMeshLtDestMacAddress. The noise floor is the measure of the signal created from the sum of all the noise sources and unwanted signals within a measurement system.")
_ClMeshLtRxLowestNoiseFloor_Type = Integer32
_ClMeshLtRxLowestNoiseFloor_Object = MibTableColumn
clMeshLtRxLowestNoiseFloor = _ClMeshLtRxLowestNoiseFloor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 15),
    _ClMeshLtRxLowestNoiseFloor_Type()
)
clMeshLtRxLowestNoiseFloor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxLowestNoiseFloor.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxLowestNoiseFloor.setUnits("dB")
if mibBuilder.loadTexts:
    clMeshLtRxLowestNoiseFloor.setDescription("The lowest Noise Floor value observed at the mesh node specified by clMeshLtDestMacAddress. The noise floor is the measure of the signal created from the sum of all the noise sources and unwanted signals within a measurement system.")
_ClMeshLtRxAvgRSSI_Type = Integer32
_ClMeshLtRxAvgRSSI_Object = MibTableColumn
clMeshLtRxAvgRSSI = _ClMeshLtRxAvgRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 16),
    _ClMeshLtRxAvgRSSI_Type()
)
clMeshLtRxAvgRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxAvgRSSI.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxAvgRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    clMeshLtRxAvgRSSI.setDescription("The average RSSI value observed at the mesh node specified by clMeshLtDestMacAddress.")
_ClMeshLtRxHighestRSSI_Type = Integer32
_ClMeshLtRxHighestRSSI_Object = MibTableColumn
clMeshLtRxHighestRSSI = _ClMeshLtRxHighestRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 17),
    _ClMeshLtRxHighestRSSI_Type()
)
clMeshLtRxHighestRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxHighestRSSI.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxHighestRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    clMeshLtRxHighestRSSI.setDescription("The highest RSSI value observed at the mesh node specified by clMeshLtDestMacAddress.")
_ClMeshLtRxLowestRSSI_Type = Integer32
_ClMeshLtRxLowestRSSI_Object = MibTableColumn
clMeshLtRxLowestRSSI = _ClMeshLtRxLowestRSSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 18),
    _ClMeshLtRxLowestRSSI_Type()
)
clMeshLtRxLowestRSSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtRxLowestRSSI.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtRxLowestRSSI.setUnits("dBm")
if mibBuilder.loadTexts:
    clMeshLtRxLowestRSSI.setDescription("The lowest RSSI value as observed at the mesh node specified by clMeshLtDestMacAddress.")


class _ClMeshLtStatus_Type(Integer32):
    """Custom type clMeshLtStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("clMeshLtStatusFailed", 1),
          ("clMeshLtStatusInProgress", 2),
          ("clMeshLtStatusSuccess", 3))
    )


_ClMeshLtStatus_Type.__name__ = "Integer32"
_ClMeshLtStatus_Object = MibTableColumn
clMeshLtStatus = _ClMeshLtStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 1, 3, 1, 1, 19),
    _ClMeshLtStatus_Type()
)
clMeshLtStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clMeshLtStatus.setStatus("current")
if mibBuilder.loadTexts:
    clMeshLtStatus.setDescription("This object indicates the status of the linktest this particular entry corresponds to. The semantics as follows. 'clMeshLtStatusFailed' - This value indicates that this particular linktest has failed. 'clMeshLtStatusInProgress' - This value indicates that the linktest is in progress. 'clMeshLtStatusSuccess' - This value indicates that linktest has succeeded.")
_CiscoLwappMeshLinkTestMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestMIBConform = _CiscoLwappMeshLinkTestMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2)
)
_CiscoLwappMeshLinkTestMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestMIBCompliances = _CiscoLwappMeshLinkTestMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 1)
)
_CiscoLwappMeshLinkTestMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappMeshLinkTestMIBGroups = _CiscoLwappMeshLinkTestMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 2)
)

# Managed Objects groups

ciscoLwappMeshLinkTestConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 2, 1)
)
ciscoLwappMeshLinkTestConfigGroup.setObjects(
    ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtPurgeTime")
)
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestConfigGroup.setDescription("This collection of objects represent the linktest parameters for configuration and result.")

ciscoLwappMeshLinkTestRunGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 2, 2)
)
ciscoLwappMeshLinkTestRunGroup.setObjects(
      *(("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtSrcMacAddress"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtDestMacAddress"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtDataRate"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtPktsPerSec"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtPktSize"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtDuration"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRowStatus"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtTxPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxGoodPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxDupPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxShortPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxBigPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxPhyErrPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxCRCErrPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxSeqErrPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxAvgSNR"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxHighestSNR"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxLowestSNR"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxAvgNoiseFloor"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxHighestNoiseFloor"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxLowestNoiseFloor"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxAvgRSSI"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxHighestRSSI"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxLowestRSSI"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestRunGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestRunGroup.setDescription("This collection of objects is used to initiate linktests and retrieve the results of the respective runs of the link test.")

ciscoLwappMeshLinkTestRunGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 2, 3)
)
ciscoLwappMeshLinkTestRunGroupRev1.setObjects(
      *(("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtSrcMacAddress"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtDestMacAddress"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtDataRateValue"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtPktsPerSec"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtPktSize"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtDuration"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRowStatus"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtTxPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxGoodPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxDupPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxShortPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxBigPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxPhyErrPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxCRCErrPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxSeqErrPkts"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxAvgSNR"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxHighestSNR"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxLowestSNR"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxAvgNoiseFloor"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxHighestNoiseFloor"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxLowestNoiseFloor"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxAvgRSSI"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxHighestRSSI"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtRxLowestRSSI"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "clMeshLtStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestRunGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestRunGroupRev1.setDescription("This collection of objects is used to initiate linktests and retrieve the results of the respective runs of the link test.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappMeshLinkTestMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 1, 1)
)
ciscoLwappMeshLinkTestMIBCompliance.setObjects(
      *(("CISCO-LWAPP-MESH-LINKTEST-MIB", "ciscoLwappMeshLinkTestConfigGroup"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "ciscoLwappMeshLinkTestRunGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMeshLinkTestMIB module.")

ciscoLwappMeshLinkTestMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 606, 2, 1, 2)
)
ciscoLwappMeshLinkTestMIBComplianceRev1.setObjects(
      *(("CISCO-LWAPP-MESH-LINKTEST-MIB", "ciscoLwappMeshLinkTestConfigGroup"),
        ("CISCO-LWAPP-MESH-LINKTEST-MIB", "ciscoLwappMeshLinkTestRunGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMeshLinkTestMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMeshLinkTestMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-MESH-LINKTEST-MIB",
    **{"ciscoLwappMeshLinkTestMIB": ciscoLwappMeshLinkTestMIB,
       "ciscoLwappMeshLinkTestMIBNotifs": ciscoLwappMeshLinkTestMIBNotifs,
       "ciscoLwappMeshLinkTestMIBObjects": ciscoLwappMeshLinkTestMIBObjects,
       "ciscoLwappMeshLinkTestConfig": ciscoLwappMeshLinkTestConfig,
       "clMeshLtPurgeTime": clMeshLtPurgeTime,
       "ciscoLwappMeshLinkTestRun": ciscoLwappMeshLinkTestRun,
       "clMeshLtTable": clMeshLtTable,
       "clMeshLtEntry": clMeshLtEntry,
       "clMeshLtIndex": clMeshLtIndex,
       "clMeshLtSrcMacAddress": clMeshLtSrcMacAddress,
       "clMeshLtDestMacAddress": clMeshLtDestMacAddress,
       "clMeshLtDataRate": clMeshLtDataRate,
       "clMeshLtPktsPerSec": clMeshLtPktsPerSec,
       "clMeshLtPktSize": clMeshLtPktSize,
       "clMeshLtDuration": clMeshLtDuration,
       "clMeshLtRowStatus": clMeshLtRowStatus,
       "clMeshLtDataRateValue": clMeshLtDataRateValue,
       "ciscoLwappMeshLinkTestStatus": ciscoLwappMeshLinkTestStatus,
       "clMeshLtResultsTable": clMeshLtResultsTable,
       "clMeshLtResultsEntry": clMeshLtResultsEntry,
       "clMeshLtTxPkts": clMeshLtTxPkts,
       "clMeshLtRxPkts": clMeshLtRxPkts,
       "clMeshLtRxGoodPkts": clMeshLtRxGoodPkts,
       "clMeshLtRxDupPkts": clMeshLtRxDupPkts,
       "clMeshLtRxShortPkts": clMeshLtRxShortPkts,
       "clMeshLtRxBigPkts": clMeshLtRxBigPkts,
       "clMeshLtRxPhyErrPkts": clMeshLtRxPhyErrPkts,
       "clMeshLtRxCRCErrPkts": clMeshLtRxCRCErrPkts,
       "clMeshLtRxSeqErrPkts": clMeshLtRxSeqErrPkts,
       "clMeshLtRxAvgSNR": clMeshLtRxAvgSNR,
       "clMeshLtRxHighestSNR": clMeshLtRxHighestSNR,
       "clMeshLtRxLowestSNR": clMeshLtRxLowestSNR,
       "clMeshLtRxAvgNoiseFloor": clMeshLtRxAvgNoiseFloor,
       "clMeshLtRxHighestNoiseFloor": clMeshLtRxHighestNoiseFloor,
       "clMeshLtRxLowestNoiseFloor": clMeshLtRxLowestNoiseFloor,
       "clMeshLtRxAvgRSSI": clMeshLtRxAvgRSSI,
       "clMeshLtRxHighestRSSI": clMeshLtRxHighestRSSI,
       "clMeshLtRxLowestRSSI": clMeshLtRxLowestRSSI,
       "clMeshLtStatus": clMeshLtStatus,
       "ciscoLwappMeshLinkTestMIBConform": ciscoLwappMeshLinkTestMIBConform,
       "ciscoLwappMeshLinkTestMIBCompliances": ciscoLwappMeshLinkTestMIBCompliances,
       "ciscoLwappMeshLinkTestMIBCompliance": ciscoLwappMeshLinkTestMIBCompliance,
       "ciscoLwappMeshLinkTestMIBComplianceRev1": ciscoLwappMeshLinkTestMIBComplianceRev1,
       "ciscoLwappMeshLinkTestMIBGroups": ciscoLwappMeshLinkTestMIBGroups,
       "ciscoLwappMeshLinkTestConfigGroup": ciscoLwappMeshLinkTestConfigGroup,
       "ciscoLwappMeshLinkTestRunGroup": ciscoLwappMeshLinkTestRunGroup,
       "ciscoLwappMeshLinkTestRunGroupRev1": ciscoLwappMeshLinkTestRunGroupRev1}
)
