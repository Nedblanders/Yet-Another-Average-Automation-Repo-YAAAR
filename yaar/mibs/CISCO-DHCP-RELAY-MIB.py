# SNMP MIB module (CISCO-DHCP-RELAY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DHCP-RELAY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:32 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "InterfaceIndexOrZero")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoDhcpRelayMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833)
)
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIB.setRevisions(
        ("2016-09-16 00:00",
         "2016-06-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIB.setLastUpdated("201609160000Z")
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIB.setDescription("description")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDhcpRelayMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDhcpRelayMIBNotifs = _CiscoDhcpRelayMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 0)
)
_CiscoDhcpRelayMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDhcpRelayMIBObjects = _CiscoDhcpRelayMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1)
)
_CiscoDhcpRelayStats_ObjectIdentity = ObjectIdentity
ciscoDhcpRelayStats = _CiscoDhcpRelayStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1)
)
_CdrStatsTable_Object = MibTable
cdrStatsTable = _CdrStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdrStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsTable.setDescription("This table holds the statistics of the DHCP RELAY operations performed by the RELAY agent running on the device.")
_CdrStatsEntry_Object = MibTableRow
cdrStatsEntry = _CdrStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1, 1)
)
cdrStatsEntry.setIndexNames(
    (0, "CISCO-DHCP-RELAY-MIB", "cdrStatsIfIndex"),
    (0, "CISCO-DHCP-RELAY-MIB", "cdrStatsPktType"),
)
if mibBuilder.loadTexts:
    cdrStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsEntry.setDescription("An entry holds the statistics of the DHCP RELAY operations performed by the RELAY agent, based on the interface index and the type of the DHCP packet. A zero value of the interface index fetches the total statistics from all the interfaces.")
_CdrStatsIfIndex_Type = InterfaceIndexOrZero
_CdrStatsIfIndex_Object = MibTableColumn
cdrStatsIfIndex = _CdrStatsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1, 1, 1),
    _CdrStatsIfIndex_Type()
)
cdrStatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdrStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsIfIndex.setDescription("The inteface index of the interface on which the RELAY configurations exist. A zero index value refers to the global RELAY statistics.")


class _CdrStatsPktType_Type(Integer32):
    """Custom type cdrStatsPktType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("discover", 1),
          ("offer", 2),
          ("request", 3),
          ("ack", 4),
          ("release", 5),
          ("decline", 6),
          ("inform", 7),
          ("nack", 8),
          ("dhcpL3Fwd", 9),
          ("nonDhcp", 10))
    )


_CdrStatsPktType_Type.__name__ = "Integer32"
_CdrStatsPktType_Object = MibTableColumn
cdrStatsPktType = _CdrStatsPktType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1, 1, 2),
    _CdrStatsPktType_Type()
)
cdrStatsPktType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdrStatsPktType.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsPktType.setDescription("The type of the DHCP protocol packet based on which the statistics are fetched upon.")
_CdrStatsPktsReceived_Type = Counter32
_CdrStatsPktsReceived_Object = MibTableColumn
cdrStatsPktsReceived = _CdrStatsPktsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1, 1, 3),
    _CdrStatsPktsReceived_Type()
)
cdrStatsPktsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrStatsPktsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsPktsReceived.setDescription("The number of packets received by the DHCP RELAY agent.")
_CdrStatsPktsForwarded_Type = Counter32
_CdrStatsPktsForwarded_Object = MibTableColumn
cdrStatsPktsForwarded = _CdrStatsPktsForwarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1, 1, 4),
    _CdrStatsPktsForwarded_Type()
)
cdrStatsPktsForwarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrStatsPktsForwarded.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsPktsForwarded.setDescription("The number of packets forwarded by the DHCP RELAY agent.")
_CdrStatsPktsDropped_Type = Counter32
_CdrStatsPktsDropped_Object = MibTableColumn
cdrStatsPktsDropped = _CdrStatsPktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 1, 1, 5),
    _CdrStatsPktsDropped_Type()
)
cdrStatsPktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrStatsPktsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsPktsDropped.setDescription("The number of packets dropped by the DHCP RELAY agent.")
_CdrDropStatsTable_Object = MibTable
cdrDropStatsTable = _CdrDropStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdrDropStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsTable.setDescription("This table holds the statistics of the DHCP RELAY packets dropped at an interface/globally in the device.")
_CdrDropStatsEntry_Object = MibTableRow
cdrDropStatsEntry = _CdrDropStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1)
)
cdrDropStatsEntry.setIndexNames(
    (0, "CISCO-DHCP-RELAY-MIB", "cdrDropStatsIfIndex"),
)
if mibBuilder.loadTexts:
    cdrDropStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsEntry.setDescription("An entry (conceptual row) in the cdrDropStatsTable.")
_CdrDropStatsIfIndex_Type = InterfaceIndexOrZero
_CdrDropStatsIfIndex_Object = MibTableColumn
cdrDropStatsIfIndex = _CdrDropStatsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 1),
    _CdrDropStatsIfIndex_Type()
)
cdrDropStatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdrDropStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsIfIndex.setDescription("The statistcs are fetched based upon this index. A zero index value refers to the global RELAY statistics.")
_CdrDropStatsRelayNotEnabled_Type = Counter32
_CdrDropStatsRelayNotEnabled_Object = MibTableColumn
cdrDropStatsRelayNotEnabled = _CdrDropStatsRelayNotEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 2),
    _CdrDropStatsRelayNotEnabled_Type()
)
cdrDropStatsRelayNotEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsRelayNotEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsRelayNotEnabled.setDescription("The number of DHCP packets dropped by the RELAY agent as the relay feature was not enabled")
_CdrDropStatsInvalidMsgType_Type = Counter32
_CdrDropStatsInvalidMsgType_Object = MibTableColumn
cdrDropStatsInvalidMsgType = _CdrDropStatsInvalidMsgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 3),
    _CdrDropStatsInvalidMsgType_Type()
)
cdrDropStatsInvalidMsgType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsInvalidMsgType.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsInvalidMsgType.setDescription("The number of DHCP packets dropped by the RELAY agent as the DHCP message type was invalid")
_CdrDropStatsInterfaceError_Type = Counter32
_CdrDropStatsInterfaceError_Object = MibTableColumn
cdrDropStatsInterfaceError = _CdrDropStatsInterfaceError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 4),
    _CdrDropStatsInterfaceError_Type()
)
cdrDropStatsInterfaceError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsInterfaceError.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsInterfaceError.setDescription("The number of DHCP packets dropped by the RELAY agent, as there was an interface related error.")
_CdrDropStatsTxFailureServer_Type = Counter32
_CdrDropStatsTxFailureServer_Object = MibTableColumn
cdrDropStatsTxFailureServer = _CdrDropStatsTxFailureServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 5),
    _CdrDropStatsTxFailureServer_Type()
)
cdrDropStatsTxFailureServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsTxFailureServer.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsTxFailureServer.setDescription("The number of DHCP packets dropped by the RELAY agent as there was a transmission failure towards the Server.")
_CdrDropStatsTxFailureClient_Type = Counter32
_CdrDropStatsTxFailureClient_Object = MibTableColumn
cdrDropStatsTxFailureClient = _CdrDropStatsTxFailureClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 6),
    _CdrDropStatsTxFailureClient_Type()
)
cdrDropStatsTxFailureClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsTxFailureClient.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsTxFailureClient.setDescription("The number of DHCP packets dropped by the RELAY agent as there was a transmission failure towards the Client.")
_CdrDropStatsUnknownOpInterface_Type = Counter32
_CdrDropStatsUnknownOpInterface_Object = MibTableColumn
cdrDropStatsUnknownOpInterface = _CdrDropStatsUnknownOpInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 7),
    _CdrDropStatsUnknownOpInterface_Type()
)
cdrDropStatsUnknownOpInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsUnknownOpInterface.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsUnknownOpInterface.setDescription("The number of DHCP packets dropped by the RELAY agent as the output Interface was unknown.")
_CdrDropStatsUnknownVrfOrInterface_Type = Counter32
_CdrDropStatsUnknownVrfOrInterface_Object = MibTableColumn
cdrDropStatsUnknownVrfOrInterface = _CdrDropStatsUnknownVrfOrInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 8),
    _CdrDropStatsUnknownVrfOrInterface_Type()
)
cdrDropStatsUnknownVrfOrInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsUnknownVrfOrInterface.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsUnknownVrfOrInterface.setDescription("The number of DHCP packets dropped by the RELAY agent as the VRF or Interface towards the Server was unknown.")
_CdrDropStatsMaxHopsExceeded_Type = Counter32
_CdrDropStatsMaxHopsExceeded_Object = MibTableColumn
cdrDropStatsMaxHopsExceeded = _CdrDropStatsMaxHopsExceeded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 9),
    _CdrDropStatsMaxHopsExceeded_Type()
)
cdrDropStatsMaxHopsExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsMaxHopsExceeded.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsMaxHopsExceeded.setDescription("The number of DHCP packets dropped by the RELAY agent, as the maximum number of hops were exceeded.")
_CdrDropStatsOpt82ValidationFailure_Type = Counter32
_CdrDropStatsOpt82ValidationFailure_Object = MibTableColumn
cdrDropStatsOpt82ValidationFailure = _CdrDropStatsOpt82ValidationFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 10),
    _CdrDropStatsOpt82ValidationFailure_Type()
)
cdrDropStatsOpt82ValidationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsOpt82ValidationFailure.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsOpt82ValidationFailure.setDescription("The number of DHCP packets dropped by the RELAY agent, as the Option 82 validation was failed.")
_CdrDropStatsMalformedPkts_Type = Counter32
_CdrDropStatsMalformedPkts_Object = MibTableColumn
cdrDropStatsMalformedPkts = _CdrDropStatsMalformedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 11),
    _CdrDropStatsMalformedPkts_Type()
)
cdrDropStatsMalformedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsMalformedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsMalformedPkts.setDescription("The number of DHCP packets dropped by the RELAY agent, as the packets were malformed.")
_CdrDropStatsUntrustablePort_Type = Counter32
_CdrDropStatsUntrustablePort_Object = MibTableColumn
cdrDropStatsUntrustablePort = _CdrDropStatsUntrustablePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 12),
    _CdrDropStatsUntrustablePort_Type()
)
cdrDropStatsUntrustablePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsUntrustablePort.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsUntrustablePort.setDescription("The number of DHCP packets dropped by the RELAY agent, as the trusted port is not configured.")
_CdrDropStatsReqDroppedOnMCT_Type = Counter32
_CdrDropStatsReqDroppedOnMCT_Object = MibTableColumn
cdrDropStatsReqDroppedOnMCT = _CdrDropStatsReqDroppedOnMCT_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 2, 1, 13),
    _CdrDropStatsReqDroppedOnMCT_Type()
)
cdrDropStatsReqDroppedOnMCT.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDropStatsReqDroppedOnMCT.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsReqDroppedOnMCT.setDescription("The number of DHCP packets dropped by the RELAY agent as the DHCP Request was dropped on MCT.")
_CdrIPv6StatsTable_Object = MibTable
cdrIPv6StatsTable = _CdrIPv6StatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cdrIPv6StatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsTable.setDescription("This table holds the statistics of the IPv6 DHCP RELAY operations performed by the RELAY agent running on the device.")
_CdrIPv6StatsEntry_Object = MibTableRow
cdrIPv6StatsEntry = _CdrIPv6StatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3, 1)
)
cdrIPv6StatsEntry.setIndexNames(
    (0, "CISCO-DHCP-RELAY-MIB", "cdrIPv6StatsIfIndex"),
    (0, "CISCO-DHCP-RELAY-MIB", "cdrIPv6StatsPktType"),
)
if mibBuilder.loadTexts:
    cdrIPv6StatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsEntry.setDescription("An entry holds the statistics of the IPv6 DHCP RELAY operations performed by the RELAY agent, based on the interface index and the type of the DHCP packet. A zero value of the interface index fetches the total statistics from all the interfaces.")
_CdrIPv6StatsIfIndex_Type = InterfaceIndexOrZero
_CdrIPv6StatsIfIndex_Object = MibTableColumn
cdrIPv6StatsIfIndex = _CdrIPv6StatsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3, 1, 1),
    _CdrIPv6StatsIfIndex_Type()
)
cdrIPv6StatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdrIPv6StatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsIfIndex.setDescription("The inteface index of the interface on which the RELAY configurations exist. A zero index value refers to the global RELAY statistics.")


class _CdrIPv6StatsPktType_Type(Integer32):
    """Custom type cdrIPv6StatsPktType based on Integer32"""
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("solicit", 1),
          ("advertise", 2),
          ("request", 3),
          ("confirm", 4),
          ("renew", 5),
          ("rebind", 6),
          ("reply", 7),
          ("release", 8),
          ("decline", 9),
          ("reconfigure", 10),
          ("infoRequest", 11),
          ("relayForward", 12),
          ("relayReply", 13),
          ("unknown", 14))
    )


_CdrIPv6StatsPktType_Type.__name__ = "Integer32"
_CdrIPv6StatsPktType_Object = MibTableColumn
cdrIPv6StatsPktType = _CdrIPv6StatsPktType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3, 1, 2),
    _CdrIPv6StatsPktType_Type()
)
cdrIPv6StatsPktType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktType.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktType.setDescription("The type of the IPv6 DHCP protocol packet based on which the statistics are fetched upon.")
_CdrIPv6StatsPktsReceived_Type = Counter32
_CdrIPv6StatsPktsReceived_Object = MibTableColumn
cdrIPv6StatsPktsReceived = _CdrIPv6StatsPktsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3, 1, 3),
    _CdrIPv6StatsPktsReceived_Type()
)
cdrIPv6StatsPktsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktsReceived.setDescription("The number of packets received by the IPv6 DHCP RELAY agent.")
_CdrIPv6StatsPktsForwarded_Type = Counter32
_CdrIPv6StatsPktsForwarded_Object = MibTableColumn
cdrIPv6StatsPktsForwarded = _CdrIPv6StatsPktsForwarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3, 1, 4),
    _CdrIPv6StatsPktsForwarded_Type()
)
cdrIPv6StatsPktsForwarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktsForwarded.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktsForwarded.setDescription("The number of packets forwarded by the IPv6 DHCP RELAY agent.")
_CdrIPv6StatsPktsDropped_Type = Counter32
_CdrIPv6StatsPktsDropped_Object = MibTableColumn
cdrIPv6StatsPktsDropped = _CdrIPv6StatsPktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 3, 1, 5),
    _CdrIPv6StatsPktsDropped_Type()
)
cdrIPv6StatsPktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsPktsDropped.setDescription("The number of packets dropped by the IPv6 DHCP RELAY agent.")
_CdrIPv6DropStatsTable_Object = MibTable
cdrIPv6DropStatsTable = _CdrIPv6DropStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cdrIPv6DropStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsTable.setDescription("This table holds the statistics of the IPv6 DHCP RELAY packets dropped at an interface/globally in the device.")
_CdrIPv6DropStatsEntry_Object = MibTableRow
cdrIPv6DropStatsEntry = _CdrIPv6DropStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1)
)
cdrIPv6DropStatsEntry.setIndexNames(
    (0, "CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsIfIndex"),
)
if mibBuilder.loadTexts:
    cdrIPv6DropStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsEntry.setDescription("An entry (conceptual row) in the cdrIPv6DropStatsTable.")
_CdrIPv6DropStatsIfIndex_Type = InterfaceIndexOrZero
_CdrIPv6DropStatsIfIndex_Object = MibTableColumn
cdrIPv6DropStatsIfIndex = _CdrIPv6DropStatsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 1),
    _CdrIPv6DropStatsIfIndex_Type()
)
cdrIPv6DropStatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsIfIndex.setDescription("The statistcs are fetched based upon this index. A zero index value refers to the global RELAY statistics.")
_CdrIPv6DropStatsRelayDisabled_Type = Counter32
_CdrIPv6DropStatsRelayDisabled_Object = MibTableColumn
cdrIPv6DropStatsRelayDisabled = _CdrIPv6DropStatsRelayDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 2),
    _CdrIPv6DropStatsRelayDisabled_Type()
)
cdrIPv6DropStatsRelayDisabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsRelayDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsRelayDisabled.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent as the relay feature was not enabled")
_CdrIPv6DropStatsMaxHopsExceeded_Type = Counter32
_CdrIPv6DropStatsMaxHopsExceeded_Object = MibTableColumn
cdrIPv6DropStatsMaxHopsExceeded = _CdrIPv6DropStatsMaxHopsExceeded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 3),
    _CdrIPv6DropStatsMaxHopsExceeded_Type()
)
cdrIPv6DropStatsMaxHopsExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsMaxHopsExceeded.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsMaxHopsExceeded.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent, as the maximum number of hops were exceeded.")
_CdrIPv6DropStatsInvalidPkts_Type = Counter32
_CdrIPv6DropStatsInvalidPkts_Object = MibTableColumn
cdrIPv6DropStatsInvalidPkts = _CdrIPv6DropStatsInvalidPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 4),
    _CdrIPv6DropStatsInvalidPkts_Type()
)
cdrIPv6DropStatsInvalidPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsInvalidPkts.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsInvalidPkts.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent as the DHCP packet was invalid")
_CdrIPv6DropStatsUnknownOpInterface_Type = Counter32
_CdrIPv6DropStatsUnknownOpInterface_Object = MibTableColumn
cdrIPv6DropStatsUnknownOpInterface = _CdrIPv6DropStatsUnknownOpInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 5),
    _CdrIPv6DropStatsUnknownOpInterface_Type()
)
cdrIPv6DropStatsUnknownOpInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsUnknownOpInterface.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsUnknownOpInterface.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent as the output Interface was unknown.")
_CdrIPv6DropStatsInvalidVRF_Type = Counter32
_CdrIPv6DropStatsInvalidVRF_Object = MibTableColumn
cdrIPv6DropStatsInvalidVRF = _CdrIPv6DropStatsInvalidVRF_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 6),
    _CdrIPv6DropStatsInvalidVRF_Type()
)
cdrIPv6DropStatsInvalidVRF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsInvalidVRF.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsInvalidVRF.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent as the VRF was invalid.")
_CdrIPv6DropStatsOptionInsertionFailed_Type = Counter32
_CdrIPv6DropStatsOptionInsertionFailed_Object = MibTableColumn
cdrIPv6DropStatsOptionInsertionFailed = _CdrIPv6DropStatsOptionInsertionFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 7),
    _CdrIPv6DropStatsOptionInsertionFailed_Type()
)
cdrIPv6DropStatsOptionInsertionFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsOptionInsertionFailed.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsOptionInsertionFailed.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent, as the option-insertion was failed.")
_CdrIPv6DropStatsDirectReplyFromServer_Type = Counter32
_CdrIPv6DropStatsDirectReplyFromServer_Object = MibTableColumn
cdrIPv6DropStatsDirectReplyFromServer = _CdrIPv6DropStatsDirectReplyFromServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 8),
    _CdrIPv6DropStatsDirectReplyFromServer_Type()
)
cdrIPv6DropStatsDirectReplyFromServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsDirectReplyFromServer.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsDirectReplyFromServer.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent due to the direct reply from server (Reconfig/Advertise/Reply).")
_CdrIPv6DropStatsIPv6AddrNotConfigured_Type = Counter32
_CdrIPv6DropStatsIPv6AddrNotConfigured_Object = MibTableColumn
cdrIPv6DropStatsIPv6AddrNotConfigured = _CdrIPv6DropStatsIPv6AddrNotConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 9),
    _CdrIPv6DropStatsIPv6AddrNotConfigured_Type()
)
cdrIPv6DropStatsIPv6AddrNotConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsIPv6AddrNotConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsIPv6AddrNotConfigured.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent as the ipv6 address was not configured.")
_CdrIPv6DropStatsInterfaceError_Type = Counter32
_CdrIPv6DropStatsInterfaceError_Object = MibTableColumn
cdrIPv6DropStatsInterfaceError = _CdrIPv6DropStatsInterfaceError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 10),
    _CdrIPv6DropStatsInterfaceError_Type()
)
cdrIPv6DropStatsInterfaceError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsInterfaceError.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsInterfaceError.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent, as there was an interface related error.")
_CdrIPv6DropStatsVpnOptionDisabled_Type = Counter32
_CdrIPv6DropStatsVpnOptionDisabled_Object = MibTableColumn
cdrIPv6DropStatsVpnOptionDisabled = _CdrIPv6DropStatsVpnOptionDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 11),
    _CdrIPv6DropStatsVpnOptionDisabled_Type()
)
cdrIPv6DropStatsVpnOptionDisabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsVpnOptionDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsVpnOptionDisabled.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent, as the VPN option was disabled.")
_CdrIPv6DropStatsIpv6ExtnHeaderPresent_Type = Counter32
_CdrIPv6DropStatsIpv6ExtnHeaderPresent_Object = MibTableColumn
cdrIPv6DropStatsIpv6ExtnHeaderPresent = _CdrIPv6DropStatsIpv6ExtnHeaderPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 12),
    _CdrIPv6DropStatsIpv6ExtnHeaderPresent_Type()
)
cdrIPv6DropStatsIpv6ExtnHeaderPresent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsIpv6ExtnHeaderPresent.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsIpv6ExtnHeaderPresent.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent, as the Ipv6 extension header was present.")
_CdrIPv6DropStatsReqDroppedOnMCT_Type = Counter32
_CdrIPv6DropStatsReqDroppedOnMCT_Object = MibTableColumn
cdrIPv6DropStatsReqDroppedOnMCT = _CdrIPv6DropStatsReqDroppedOnMCT_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 1, 1, 4, 1, 13),
    _CdrIPv6DropStatsReqDroppedOnMCT_Type()
)
cdrIPv6DropStatsReqDroppedOnMCT.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsReqDroppedOnMCT.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsReqDroppedOnMCT.setDescription("The number of DHCP packets dropped by the IPv6 RELAY agent as the DHCP Request was dropped on MCT.")
_CiscoDhcpRelayMIBConform_ObjectIdentity = ObjectIdentity
ciscoDhcpRelayMIBConform = _CiscoDhcpRelayMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2)
)
_CiscoDhcpRelayMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDhcpRelayMIBCompliances = _CiscoDhcpRelayMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 1)
)
_CiscoDhcpRelayMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDhcpRelayMIBGroups = _CiscoDhcpRelayMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 2)
)

# Managed Objects groups

cdrStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 2, 1)
)
cdrStatsGroup.setObjects(
      *(("CISCO-DHCP-RELAY-MIB", "cdrStatsPktsReceived"),
        ("CISCO-DHCP-RELAY-MIB", "cdrStatsPktsForwarded"),
        ("CISCO-DHCP-RELAY-MIB", "cdrStatsPktsDropped"))
)
if mibBuilder.loadTexts:
    cdrStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdrStatsGroup.setDescription("A collection of objects providing the DHCP RELAY related packets statistics.")

cdrDropStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 2, 2)
)
cdrDropStatsGroup.setObjects(
      *(("CISCO-DHCP-RELAY-MIB", "cdrDropStatsRelayNotEnabled"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsInvalidMsgType"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsInterfaceError"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsTxFailureServer"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsTxFailureClient"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsUnknownOpInterface"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsUnknownVrfOrInterface"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsMaxHopsExceeded"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsOpt82ValidationFailure"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsMalformedPkts"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsUntrustablePort"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsReqDroppedOnMCT"))
)
if mibBuilder.loadTexts:
    cdrDropStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdrDropStatsGroup.setDescription("A collection of objects providing the statistics of the DHCP RELAY packets dropped by the DHCP relay agent.")

cdrIPv6StatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 2, 3)
)
cdrIPv6StatsGroup.setObjects(
      *(("CISCO-DHCP-RELAY-MIB", "cdrIPv6StatsPktsReceived"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6StatsPktsForwarded"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6StatsPktsDropped"))
)
if mibBuilder.loadTexts:
    cdrIPv6StatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6StatsGroup.setDescription("A collection of objects providing the DHCP IPv6 RELAY related packets statistics.")

cdrIPv6DropStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 2, 4)
)
cdrIPv6DropStatsGroup.setObjects(
      *(("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsRelayDisabled"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsMaxHopsExceeded"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsInvalidPkts"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsUnknownOpInterface"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsInvalidVRF"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsOptionInsertionFailed"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsDirectReplyFromServer"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsInterfaceError"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsIPv6AddrNotConfigured"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsVpnOptionDisabled"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsIpv6ExtnHeaderPresent"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsReqDroppedOnMCT"))
)
if mibBuilder.loadTexts:
    cdrIPv6DropStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdrIPv6DropStatsGroup.setDescription("A collection of objects providing the statistics of the DHCP RELAY packets dropped by the IPv6 DHCP relay agent.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDhcpRelayMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 833, 2, 1, 1)
)
ciscoDhcpRelayMIBCompliance.setObjects(
      *(("CISCO-DHCP-RELAY-MIB", "cdrStatsGroup"),
        ("CISCO-DHCP-RELAY-MIB", "cdrDropStatsGroup"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6StatsGroup"),
        ("CISCO-DHCP-RELAY-MIB", "cdrIPv6DropStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDhcpRelayMIBCompliance.setDescription("This is a default module-compliance containing default object groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DHCP-RELAY-MIB",
    **{"ciscoDhcpRelayMIB": ciscoDhcpRelayMIB,
       "ciscoDhcpRelayMIBNotifs": ciscoDhcpRelayMIBNotifs,
       "ciscoDhcpRelayMIBObjects": ciscoDhcpRelayMIBObjects,
       "ciscoDhcpRelayStats": ciscoDhcpRelayStats,
       "cdrStatsTable": cdrStatsTable,
       "cdrStatsEntry": cdrStatsEntry,
       "cdrStatsIfIndex": cdrStatsIfIndex,
       "cdrStatsPktType": cdrStatsPktType,
       "cdrStatsPktsReceived": cdrStatsPktsReceived,
       "cdrStatsPktsForwarded": cdrStatsPktsForwarded,
       "cdrStatsPktsDropped": cdrStatsPktsDropped,
       "cdrDropStatsTable": cdrDropStatsTable,
       "cdrDropStatsEntry": cdrDropStatsEntry,
       "cdrDropStatsIfIndex": cdrDropStatsIfIndex,
       "cdrDropStatsRelayNotEnabled": cdrDropStatsRelayNotEnabled,
       "cdrDropStatsInvalidMsgType": cdrDropStatsInvalidMsgType,
       "cdrDropStatsInterfaceError": cdrDropStatsInterfaceError,
       "cdrDropStatsTxFailureServer": cdrDropStatsTxFailureServer,
       "cdrDropStatsTxFailureClient": cdrDropStatsTxFailureClient,
       "cdrDropStatsUnknownOpInterface": cdrDropStatsUnknownOpInterface,
       "cdrDropStatsUnknownVrfOrInterface": cdrDropStatsUnknownVrfOrInterface,
       "cdrDropStatsMaxHopsExceeded": cdrDropStatsMaxHopsExceeded,
       "cdrDropStatsOpt82ValidationFailure": cdrDropStatsOpt82ValidationFailure,
       "cdrDropStatsMalformedPkts": cdrDropStatsMalformedPkts,
       "cdrDropStatsUntrustablePort": cdrDropStatsUntrustablePort,
       "cdrDropStatsReqDroppedOnMCT": cdrDropStatsReqDroppedOnMCT,
       "cdrIPv6StatsTable": cdrIPv6StatsTable,
       "cdrIPv6StatsEntry": cdrIPv6StatsEntry,
       "cdrIPv6StatsIfIndex": cdrIPv6StatsIfIndex,
       "cdrIPv6StatsPktType": cdrIPv6StatsPktType,
       "cdrIPv6StatsPktsReceived": cdrIPv6StatsPktsReceived,
       "cdrIPv6StatsPktsForwarded": cdrIPv6StatsPktsForwarded,
       "cdrIPv6StatsPktsDropped": cdrIPv6StatsPktsDropped,
       "cdrIPv6DropStatsTable": cdrIPv6DropStatsTable,
       "cdrIPv6DropStatsEntry": cdrIPv6DropStatsEntry,
       "cdrIPv6DropStatsIfIndex": cdrIPv6DropStatsIfIndex,
       "cdrIPv6DropStatsRelayDisabled": cdrIPv6DropStatsRelayDisabled,
       "cdrIPv6DropStatsMaxHopsExceeded": cdrIPv6DropStatsMaxHopsExceeded,
       "cdrIPv6DropStatsInvalidPkts": cdrIPv6DropStatsInvalidPkts,
       "cdrIPv6DropStatsUnknownOpInterface": cdrIPv6DropStatsUnknownOpInterface,
       "cdrIPv6DropStatsInvalidVRF": cdrIPv6DropStatsInvalidVRF,
       "cdrIPv6DropStatsOptionInsertionFailed": cdrIPv6DropStatsOptionInsertionFailed,
       "cdrIPv6DropStatsDirectReplyFromServer": cdrIPv6DropStatsDirectReplyFromServer,
       "cdrIPv6DropStatsIPv6AddrNotConfigured": cdrIPv6DropStatsIPv6AddrNotConfigured,
       "cdrIPv6DropStatsInterfaceError": cdrIPv6DropStatsInterfaceError,
       "cdrIPv6DropStatsVpnOptionDisabled": cdrIPv6DropStatsVpnOptionDisabled,
       "cdrIPv6DropStatsIpv6ExtnHeaderPresent": cdrIPv6DropStatsIpv6ExtnHeaderPresent,
       "cdrIPv6DropStatsReqDroppedOnMCT": cdrIPv6DropStatsReqDroppedOnMCT,
       "ciscoDhcpRelayMIBConform": ciscoDhcpRelayMIBConform,
       "ciscoDhcpRelayMIBCompliances": ciscoDhcpRelayMIBCompliances,
       "ciscoDhcpRelayMIBCompliance": ciscoDhcpRelayMIBCompliance,
       "ciscoDhcpRelayMIBGroups": ciscoDhcpRelayMIBGroups,
       "cdrStatsGroup": cdrStatsGroup,
       "cdrDropStatsGroup": cdrDropStatsGroup,
       "cdrIPv6StatsGroup": cdrIPv6StatsGroup,
       "cdrIPv6DropStatsGroup": cdrIPv6DropStatsGroup}
)
