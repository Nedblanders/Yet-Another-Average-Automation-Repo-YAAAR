# SNMP MIB module (CISCO-CDMA-PDSN-CRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDMA-PDSN-CRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:16 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCdmaPdsnCrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957)
)
if mibBuilder.loadTexts:
    ciscoCdmaPdsnCrpMIB.setRevisions(
        ("2004-07-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdmaPdsnCrpMIB.setLastUpdated("200407270000Z")
if mibBuilder.loadTexts:
    ciscoCdmaPdsnCrpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdmaPdsnCrpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cdma@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdmaPdsnCrpMIB.setDescription("This MIB is to support the Closed RP feature of CDMA PDSN that supports wireless data communication through 3G CDMA radio access technology. PDSN acts as a foreign agent that establishes, maintains and terminates the link layer to a mobile station. The high level architecture of a third generation CDMA2000 network is shown below: +========+=+ +=========+ +=========+ | RAdio |P| | | Data | Home | | Network|C|- Closed RP -| PDSN |- Core -| Network | | (RAN) |F| Interface | | Network | | +========+=+ +=========+ (DCN) +=========+ /|\\ Foreign Agent Home Agent | (FA) (HA) | Visited Access | Provider Network | \\|/ +========+ | Mobile | | Station| | (MS) | +========+ The following diagram illustrates protocols usage by the CDMA2000 network elements: MS ===== RAN ======== PDSN ======== DCN ====== Home Network | | Closed RP | | | +=signaling==+ | | | | | +...L2TP/L2F tunnelling..+ | | | +======== PPP ========+ | | | | | +..Mobile IP tunnelling..+ | | | | | | +=================Mobile IP====================+ | | | | +======================data====================+ The CDMA PDSN CRP MIB provides operational information for a Closed RP implementation. The following areas are managed: 1) Global PDSN information. This area contains generic information such as the number of incoming call requests, incoming call replies etc., Acronyms and terms: CDMA Code Division Multiple Access DCN Data Core Network ESN Electronic Serial Number FA Foreign Agent HA Home Agent IMSI International Mobile Station Identifier IS In service IRM International Roaming MIN MC Mobile Client MIN Mobile Identifier Number MSID Mobile Station Identifier MS Mobile Station MN Mobile Node MoIP Mobile IP NAI Network Access Identifier OOS Out of service PCF Packet Control Function PDSN Packet Data Serving Node RAN Radio Network RP Radio Packet CANID Current Access Network Identifier PANID Previous Access Network Identifier BSID Base Station Identifier CVSE Customer/Vendor Specific Extension SO/So Service Option. The Service Option is a parameter that specifies the air interface between MS and RN for packet data service. Mobile Station/ A host or router that changes its Mobile Node point of attachment from one network or subnetwork to another. A mobile node may change its location without changing its IP address. Mobile IP Protocol enhancements that allow transparent routing of IP datagrams to mobile nodes. Refer to RFC 2002 for more details. Mobile Client A component which can interact with MoIP entities such as Foreign Agent and Home Agent. Home Agent A router on a mobile node's home network which tunnels datagrams for delivery to the mobile node when it is away from home, and maintains current location information for the mobile node. Refer to RFC 2002 for more details. Foreign Agent A router on a mobile node's visited network which provides routing services to the mobile node while registered. The foreign agent delivers datagrams to the mobile node that were tunneled by the mobile node's home agent. For datagrams sent by a mobile node, the foreign agent may serve as a default router for registered mobile nodes. Refer to RFC 2002 for more details. Proxy Mechanism used by PDSN to provide Mobile Ip MoIP services to a MS which does not implement a mobile client. PDSN will be the proxy MC for the MS. Simple IP IP routing used by a MS when MoIP services are not needed. PDSN flow A conversation between one user (identified by an IP address) and a HA using a PDSN session. PDSN session A PPP connection between a MS and the PDSN. One session may contain one or multiple PDSN flows. PCF Physical interface connecting the RAN to a PDSN L2TP Layer 2 Tunneling Protocol ICRQ Incoming Call Request ICRP Incoming Call Reply ICCN Incoming Call Connected CDN Call Disconnect.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CcpcMIBObjects_ObjectIdentity = ObjectIdentity
ccpcMIBObjects = _CcpcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1)
)
_CcpcSystemInfo_ObjectIdentity = ObjectIdentity
ccpcSystemInfo = _CcpcSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 1)
)
_CcpcEnabled_Type = TruthValue
_CcpcEnabled_Object = MibScalar
ccpcEnabled = _CcpcEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 1, 1),
    _CcpcEnabled_Type()
)
ccpcEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ccpcEnabled.setDescription("An indication of whether CRP feature is enabled.")
_CcpcSessionTotal_Type = Gauge32
_CcpcSessionTotal_Object = MibScalar
ccpcSessionTotal = _CcpcSessionTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 1, 2),
    _CcpcSessionTotal_Type()
)
ccpcSessionTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcSessionTotal.setStatus("current")
if mibBuilder.loadTexts:
    ccpcSessionTotal.setDescription("The total number of sessions currently established with this system.")
_CcpcPerfStats_ObjectIdentity = ObjectIdentity
ccpcPerfStats = _CcpcPerfStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2)
)
_CcpcPcfPerfStatsTable_Object = MibTable
ccpcPcfPerfStatsTable = _CcpcPcfPerfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccpcPcfPerfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfPerfStatsTable.setDescription("PDSN PCF table. Contains the reference about PCF in the RAN currently interacting with the PDSN. An entry is created when a L2TP tunnel is established with PCF. An entry is deleted when the tunnel is deleted.")
_CcpcPcfPerfStatsEntry_Object = MibTableRow
ccpcPcfPerfStatsEntry = _CcpcPcfPerfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1)
)
ccpcPcfPerfStatsEntry.setIndexNames(
    (0, "CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfIpAddressType"),
    (0, "CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfIpAddress"),
)
if mibBuilder.loadTexts:
    ccpcPcfPerfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfPerfStatsEntry.setDescription("A conceptual row in the PCF CRP Stats table.")
_CcpcPcfIpAddressType_Type = InetAddressType
_CcpcPcfIpAddressType_Object = MibTableColumn
ccpcPcfIpAddressType = _CcpcPcfIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 1),
    _CcpcPcfIpAddressType_Type()
)
ccpcPcfIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccpcPcfIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfIpAddressType.setDescription("Represents the type of the address specified by ccpcPcfIpAddress.")
_CcpcPcfIpAddress_Type = InetAddress
_CcpcPcfIpAddress_Object = MibTableColumn
ccpcPcfIpAddress = _CcpcPcfIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 2),
    _CcpcPcfIpAddress_Type()
)
ccpcPcfIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccpcPcfIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfIpAddress.setDescription("The IP address of the PCF that serves the mobile node.")
_CcpcPcfRcvdIcrqs_Type = Counter32
_CcpcPcfRcvdIcrqs_Object = MibTableColumn
ccpcPcfRcvdIcrqs = _CcpcPcfRcvdIcrqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 3),
    _CcpcPcfRcvdIcrqs_Type()
)
ccpcPcfRcvdIcrqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfRcvdIcrqs.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfRcvdIcrqs.setDescription("Total number of Incoming-Call-Requests received to establish a L2TP session since the L2TP tunnel was established with PCF.")
_CcpcPcfAcptdIcrqs_Type = Counter32
_CcpcPcfAcptdIcrqs_Object = MibTableColumn
ccpcPcfAcptdIcrqs = _CcpcPcfAcptdIcrqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 4),
    _CcpcPcfAcptdIcrqs_Type()
)
ccpcPcfAcptdIcrqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfAcptdIcrqs.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfAcptdIcrqs.setDescription("Total number of Incoming-Call-Requests accepted since the L2TP tunnel was established with PCF.")
_CcpcPcfDroppedIcrqs_Type = Counter32
_CcpcPcfDroppedIcrqs_Object = MibTableColumn
ccpcPcfDroppedIcrqs = _CcpcPcfDroppedIcrqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 5),
    _CcpcPcfDroppedIcrqs_Type()
)
ccpcPcfDroppedIcrqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfDroppedIcrqs.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfDroppedIcrqs.setDescription("Total number of Incoming-Call-Requests denied since the L2TP tunnel was established with PCF.")
_CcpcPcfSentIcrps_Type = Counter32
_CcpcPcfSentIcrps_Object = MibTableColumn
ccpcPcfSentIcrps = _CcpcPcfSentIcrps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 6),
    _CcpcPcfSentIcrps_Type()
)
ccpcPcfSentIcrps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfSentIcrps.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfSentIcrps.setDescription("Total number of Incoming-Call-Replies sent since the L2TP tunnel was established with PCF.")
_CcpcPcfRcvdIccns_Type = Counter32
_CcpcPcfRcvdIccns_Object = MibTableColumn
ccpcPcfRcvdIccns = _CcpcPcfRcvdIccns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 7),
    _CcpcPcfRcvdIccns_Type()
)
ccpcPcfRcvdIccns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfRcvdIccns.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfRcvdIccns.setDescription("Total number of Incoming-Call-Connected messages received since the L2TP tunnel was established with PCF.")
_CcpcPcfAcptdIccns_Type = Counter32
_CcpcPcfAcptdIccns_Object = MibTableColumn
ccpcPcfAcptdIccns = _CcpcPcfAcptdIccns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 8),
    _CcpcPcfAcptdIccns_Type()
)
ccpcPcfAcptdIccns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfAcptdIccns.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfAcptdIccns.setDescription("Total number of Incoming-Call-Connected messages accepted since the L2TP tunnel was established with PCF.")
_CcpcPcfDroppedIccns_Type = Counter32
_CcpcPcfDroppedIccns_Object = MibTableColumn
ccpcPcfDroppedIccns = _CcpcPcfDroppedIccns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 9),
    _CcpcPcfDroppedIccns_Type()
)
ccpcPcfDroppedIccns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfDroppedIccns.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfDroppedIccns.setDescription("Total number of Incoming-Call-Connected messages accepted since the L2TP tunnel was established with PCF.")
_CcpcPcfRcvdCdns_Type = Counter32
_CcpcPcfRcvdCdns_Object = MibTableColumn
ccpcPcfRcvdCdns = _CcpcPcfRcvdCdns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 10),
    _CcpcPcfRcvdCdns_Type()
)
ccpcPcfRcvdCdns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfRcvdCdns.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfRcvdCdns.setDescription("Total number of Call-Disconnect-Notify messages received to tear down L2TP session since the L2TP tunnel was established with PCF.")
_CcpcPcfSentCdns_Type = Counter32
_CcpcPcfSentCdns_Object = MibTableColumn
ccpcPcfSentCdns = _CcpcPcfSentCdns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 11),
    _CcpcPcfSentCdns_Type()
)
ccpcPcfSentCdns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfSentCdns.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfSentCdns.setDescription("Total number of Call-Disconnect-Notify messages sent to PCF to tear down L2TP session since the L2TP tunnel was established with PCF.")
_CcpcPcfDroppedCdns_Type = Counter32
_CcpcPcfDroppedCdns_Object = MibTableColumn
ccpcPcfDroppedCdns = _CcpcPcfDroppedCdns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 12),
    _CcpcPcfDroppedCdns_Type()
)
ccpcPcfDroppedCdns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfDroppedCdns.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfDroppedCdns.setDescription("Total number of Call-Disconnect-Notify messages dropped since the L2TP tunnel was established with PCF.")
_CcpcPcfRcvdZlbs_Type = Counter32
_CcpcPcfRcvdZlbs_Object = MibTableColumn
ccpcPcfRcvdZlbs = _CcpcPcfRcvdZlbs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 13),
    _CcpcPcfRcvdZlbs_Type()
)
ccpcPcfRcvdZlbs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfRcvdZlbs.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfRcvdZlbs.setDescription("Total number of Zero-Length-Buffer messages received since the L2TP tunnel was established with PCF.")
_CcpcPcfSentZlbs_Type = Counter32
_CcpcPcfSentZlbs_Object = MibTableColumn
ccpcPcfSentZlbs = _CcpcPcfSentZlbs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 1, 2, 1, 1, 14),
    _CcpcPcfSentZlbs_Type()
)
ccpcPcfSentZlbs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccpcPcfSentZlbs.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPcfSentZlbs.setDescription("Total number of Zero-Length-Buffer messages sent since the L2TP tunnel was established with PCF.")
_CcpcMIBConformance_ObjectIdentity = ObjectIdentity
ccpcMIBConformance = _CcpcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 2)
)
_CcpcMIBCompliances_ObjectIdentity = ObjectIdentity
ccpcMIBCompliances = _CcpcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 2, 1)
)
_CcpcMIBGroups_ObjectIdentity = ObjectIdentity
ccpcMIBGroups = _CcpcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 2, 2)
)

# Managed Objects groups

ccpcSystemGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 2, 2, 1)
)
ccpcSystemGrp.setObjects(
      *(("CISCO-CDMA-PDSN-CRP-MIB", "ccpcEnabled"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcSessionTotal"))
)
if mibBuilder.loadTexts:
    ccpcSystemGrp.setStatus("current")
if mibBuilder.loadTexts:
    ccpcSystemGrp.setDescription("A collection of objects needed for PDSN R2.1 network management.")

ccpcPerfGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 2, 2, 2)
)
ccpcPerfGrp.setObjects(
      *(("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfRcvdIcrqs"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfAcptdIcrqs"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfDroppedIcrqs"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfSentIcrps"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfRcvdIccns"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfAcptdIccns"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfDroppedIccns"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfRcvdCdns"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfSentCdns"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfDroppedCdns"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfRcvdZlbs"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPcfSentZlbs"))
)
if mibBuilder.loadTexts:
    ccpcPerfGrp.setStatus("current")
if mibBuilder.loadTexts:
    ccpcPerfGrp.setDescription("A collection of objects needed for PDSN R1.2 network management.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ccpcMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 957, 2, 1, 1)
)
ccpcMIBCompliance.setObjects(
      *(("CISCO-CDMA-PDSN-CRP-MIB", "ccpcSystemGrp"),
        ("CISCO-CDMA-PDSN-CRP-MIB", "ccpcPerfGrp"))
)
if mibBuilder.loadTexts:
    ccpcMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccpcMIBCompliance.setDescription("The compliance statement for entities which implement the CDMA PDSN Management MIB for R2.0")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDMA-PDSN-CRP-MIB",
    **{"ciscoCdmaPdsnCrpMIB": ciscoCdmaPdsnCrpMIB,
       "ccpcMIBObjects": ccpcMIBObjects,
       "ccpcSystemInfo": ccpcSystemInfo,
       "ccpcEnabled": ccpcEnabled,
       "ccpcSessionTotal": ccpcSessionTotal,
       "ccpcPerfStats": ccpcPerfStats,
       "ccpcPcfPerfStatsTable": ccpcPcfPerfStatsTable,
       "ccpcPcfPerfStatsEntry": ccpcPcfPerfStatsEntry,
       "ccpcPcfIpAddressType": ccpcPcfIpAddressType,
       "ccpcPcfIpAddress": ccpcPcfIpAddress,
       "ccpcPcfRcvdIcrqs": ccpcPcfRcvdIcrqs,
       "ccpcPcfAcptdIcrqs": ccpcPcfAcptdIcrqs,
       "ccpcPcfDroppedIcrqs": ccpcPcfDroppedIcrqs,
       "ccpcPcfSentIcrps": ccpcPcfSentIcrps,
       "ccpcPcfRcvdIccns": ccpcPcfRcvdIccns,
       "ccpcPcfAcptdIccns": ccpcPcfAcptdIccns,
       "ccpcPcfDroppedIccns": ccpcPcfDroppedIccns,
       "ccpcPcfRcvdCdns": ccpcPcfRcvdCdns,
       "ccpcPcfSentCdns": ccpcPcfSentCdns,
       "ccpcPcfDroppedCdns": ccpcPcfDroppedCdns,
       "ccpcPcfRcvdZlbs": ccpcPcfRcvdZlbs,
       "ccpcPcfSentZlbs": ccpcPcfSentZlbs,
       "ccpcMIBConformance": ccpcMIBConformance,
       "ccpcMIBCompliances": ccpcMIBCompliances,
       "ccpcMIBCompliance": ccpcMIBCompliance,
       "ccpcMIBGroups": ccpcMIBGroups,
       "ccpcSystemGrp": ccpcSystemGrp,
       "ccpcPerfGrp": ccpcPerfGrp}
)
