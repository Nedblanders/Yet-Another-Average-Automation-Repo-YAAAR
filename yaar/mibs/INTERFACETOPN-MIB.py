# SNMP MIB module (INTERFACETOPN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\INTERFACETOPN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:32:14 2026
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

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(OwnerString,
 rmon) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString",
    "rmon")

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
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

interfaceTopNMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 16, 27)
)
if mibBuilder.loadTexts:
    interfaceTopNMIB.setLastUpdated("200103270000Z")
if mibBuilder.loadTexts:
    interfaceTopNMIB.setOrganization("IETF RMON MIB Working Group")
if mibBuilder.loadTexts:
    interfaceTopNMIB.setContactInfo(" Dan Romascanu Avaya Inc. Tel: +972-3-645-8414 Email: dromasca@avaya.com")
if mibBuilder.loadTexts:
    interfaceTopNMIB.setDescription("The MIB module for sorting device interfaces for RMON and SMON monitoring in a multiple device implementation.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_InterfaceTopNObjects_ObjectIdentity = ObjectIdentity
interfaceTopNObjects = _InterfaceTopNObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 27, 1)
)


class _InterfaceTopNCaps_Type(Bits):
    """Custom type interfaceTopNCaps based on Bits"""
    namedValues = NamedValues(
        *(("ifInOctets", 0),
          ("ifInUcastPkts", 1),
          ("ifInNUcastPkts", 2),
          ("ifInDiscards", 3),
          ("ifInErrors", 4),
          ("ifInUnknownProtos", 5),
          ("ifOutOctets", 6),
          ("ifOutUcastPkts", 7),
          ("ifOutNUcastPkts", 8),
          ("ifOutDiscards", 9),
          ("ifOutErrors", 10),
          ("ifInMulticastPkts", 11),
          ("ifInBroadcastPkts", 12),
          ("ifOutMulticastPkts", 13),
          ("ifOutBroadcastPkts", 14),
          ("ifHCInOctets", 15),
          ("ifHCInUcastPkts", 16),
          ("ifHCInMulticastPkts", 17),
          ("ifHCInBroadcastPkts", 18),
          ("ifHCOutOctets", 19),
          ("ifHCOutUcastPkts", 20),
          ("ifHCOutMulticastPkts", 21),
          ("ifHCOutBroadcastPkts", 22),
          ("dot3StatsAlignmentErrors", 23),
          ("dot3StatsFCSErrors", 24),
          ("dot3StatsSingleCollisionFrames", 25),
          ("dot3StatsMultipleCollisionFrames", 26),
          ("dot3StatsSQETestErrors", 27),
          ("dot3StatsDeferredTransmissions", 28),
          ("dot3StatsLateCollisions", 29),
          ("dot3StatsExcessiveCollisions", 30),
          ("dot3StatsInternalMacTxErrors", 31),
          ("dot3StatsCarrierSenseErrors", 32),
          ("dot3StatsFrameTooLongs", 33),
          ("dot3StatsInternalMacRxErrors", 34),
          ("dot3StatsSymbolErrors", 35),
          ("dot3InPauseFrames", 36),
          ("dot3OutPauseFrames", 37),
          ("dot5StatsLineErrors", 38),
          ("dot5StatsBurstErrors", 39),
          ("dot5StatsACErrors", 40),
          ("dot5StatsAbortTransErrors", 41),
          ("dot5StatsInternalErrors", 42),
          ("dot5StatsLostFrameErrors", 43),
          ("dot5StatsReceiveCongestions", 44),
          ("dot5StatsFrameCopiedErrors", 45),
          ("dot5StatsTokenErrors", 46),
          ("dot5StatsSoftErrors", 47),
          ("dot5StatsHardErrors", 48),
          ("dot5StatsSignalLoss", 49),
          ("dot5StatsTransmitBeacons", 50),
          ("dot5StatsRecoverys", 51),
          ("dot5StatsLobeWires", 52),
          ("dot5StatsRemoves", 53),
          ("dot5StatsSingles", 54),
          ("dot5StatsFreqErrors", 55),
          ("etherStatsDropEvents", 56),
          ("etherStatsOctets", 57),
          ("etherStatsPkts", 58),
          ("etherStatsBroadcastPkts", 59),
          ("etherStatsMulticastPkts", 60),
          ("etherStatsCRCAlignErrors", 61),
          ("etherStatsUndersizePkts", 62),
          ("etherStatsOversizePkts", 63),
          ("etherStatsFragments", 64),
          ("etherStatsJabbers", 65),
          ("etherStatsCollisions", 66),
          ("etherStatsPkts64Octets", 67),
          ("etherStatsPkts65to127Octets", 68),
          ("etherStatsPkts128to255Octets", 69),
          ("etherStatsPkts256to511Octets", 70),
          ("etherStatsPkts512to1023Octets", 71),
          ("etherStatsPkts1024to1518Octets", 72),
          ("dot1dTpPortInFrames", 73),
          ("dot1dTpPortOutFrames", 74),
          ("dot1dTpPortInDiscards", 75))
    )

_InterfaceTopNCaps_Type.__name__ = "Bits"
_InterfaceTopNCaps_Object = MibScalar
interfaceTopNCaps = _InterfaceTopNCaps_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 1),
    _InterfaceTopNCaps_Type()
)
interfaceTopNCaps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNCaps.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNCaps.setDescription("The type(s) of sorting capabilities supported by the agent. If the agent can perform sorting of interfaces according to the values of ifInOctets, as defined in [RFC2863], then the 'ifInOctets' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInUcastPkts, as defined in [RFC2863], then the 'ifInUcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInNUcastPkts, as defined in [RFC2863], then the 'ifInNUcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInDiscards, as defined in [RFC2863], then the 'ifInDiscards' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInErrors, as defined in [RFC2863], then the 'ifInErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInUnknownProtocols, as defined in [RFC2863], then the 'ifInUnknownProtocols' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutOctets, as defined in [RFC2863], then the 'ifOutOctets' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutUcastPackets, as defined in [RFC2863], then the 'ifOutUcastPackets' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutNUcastPackets, as defined in [RFC2863], then the 'ifOutNUcastPackets' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutDiscards, as defined in [RFC2863], then the 'ifOutDiscards' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutErrors, as defined in [RFC2863], then the 'ifOutErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInMulticastPkts, as defined in [RFC2863], then the 'ifInMulticastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifInBroadcastPkts, as defined in [RFC2863], then the 'ifInBroadcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutMulticastPkts, as defined in [RFC2863], then the 'ifOutMulticastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifOutBroadcastPkts, as defined in [RFC2863], then the 'ifOutBroadcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCInOctets, as defined in [RFC2863], then the 'ifHCInOctets' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCInMulticastPkts, as defined in [RFC2863], then the 'ifHCInMulticastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCInBroadcastPkts, as defined in [RFC2863], then the 'ifHCInBroadcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCOutOctets, as defined in [RFC2863], then the 'ifHCOutOctets' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCOutUcastPkts, as defined in [RFC2863], then the 'ifHCOutUcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCOutMulticastPkts, as defined in [RFC2863], then the 'ifHCOutMulticastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of ifHCOutBroadcastPkts, as defined in [RFC2863], then the 'ifHCOutBroadcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsAlignmentErrors, as defined in [RFC2665], then the 'dot3StatsAlignmentErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsFCSErrors, as defined in [RFC2665], then the 'dot3StatsFCSErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsSingleCollisionFrames, as defined in [RFC2665],then the 'dot3StatsSingleCollisionFrames' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsSQETestErrors, as defined in [RFC2665], then the 'dot3StatsSQETestErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsDeferredTransmissions, as defined in [RFC2665], then the 'dot3StatsDeferredTransmissions' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsLateCollisions, as defined in [RFC2665], then the 'dot3StatsLateCollisions' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsExcessiveCollisions, as defined in [RFC2665], then the 'dot3StatsExcessiveCollisions' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsInternalMacTxErrors, as defined in [RFC2665],then the 'dot3StatsInternalMacTxErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsCarrierSenseErrors, as defined in [RFC2665], then the 'dot3StatsCarrierSenseErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsFrameTooLongs, as defined in [RFC2665], then the 'dot3StatsFrameTooLongs' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsInternalMacRxErrors, as defined in [RFC2665], then the 'dot3StatsInternalMacRxErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3StatsSymbolErrors, as defined in [RFC2665], then the 'dot3StatsSymbolErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3InPauseFrames, as defined in [RFC2665], then the 'dot3InPauseFrames' bit will be set. If the agent can perform sorting of interfaces according to the values of dot3OutPauseFrames, as defined in [RFC2665], then the 'dot3OutPauseFrames' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsLineErrors, as defined in [RFC1748], then the 'dot5StatsLineErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsBurstErrors, as defined in [RFC1748], then the 'dot5StatsBurstErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsACErrors, as defined in [RFC1748], then the 'dot5StatsACErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsAbortTransErrors, as defined in [RFC1748], then the 'dot5StatsAbortTransErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsInternalErrors, as defined in [RFC1748], then the 'dot5StatsInternalErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsLostFrameErrors, as defined in [RFC1748], then the 'dot5StatsLostFrameErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsReceiveCongestionErrors, as defined in [RFC1748], then the 'dot5StatsReceiveCongestionErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsFrameCopiedErrors, as defined in [RFC1748], then the 'dot5StatsFrameCopiedErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsTokenErrors, as defined in [RFC1748], then the 'dot5StatsTokenErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsSoftErrors, as defined in [RFC1748], then the 'dot5StatsSoftErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsHardErrors, as defined in [RFC1748], then the 'dot5StatsHardErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsSignalLoss, as defined in [RFC1748], then the 'dot5StatsSignalLoss' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsTransmitBeacons, as defined in [RFC1748], then the 'dot5StatsTransmitBeacons' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsRecoverys, as defined in [RFC1748], then the 'dot5StatsRecoverys' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsLobeWires, as defined in [RFC1748], then the 'dot5StatsLobeWires' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsRemoves, as defined in [RFC1748], then the 'dot5StatsRemoves' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsSingles, as defined in [RFC1748], then the 'dot5StatsSingles' bit will be set. If the agent can perform sorting of interfaces according to the values of dot5StatsFreqErrors, as defined in [RFC1748], then the 'dot5StatsFreqErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsDropEvents, as defined in [RFC2819], then the 'etherStatsDropEvents' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsOctets, as defined in [RFC2819], then the 'etherStatsOctets' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts, as defined in [RFC2819], then the 'etherStatsPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsBroadcastPkts, as defined in [RFC2819], then the 'etherStatsBroadcastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsMulticastPkts, as defined in [RFC2819], then the 'etherStatsMulticastPkts' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsCRCAlignErrors, as defined in [RFC2819], then the 'etherStatsCRCAlignErrors' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsUndersizePkts, as defined in [RFC2819], then the 'etherStatsUndersizePkts' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsOversizePkts, as defined in [RFC2819], then the 'etherStatsOversizePkts' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsFragments, as defined in [RFC2819], then the 'etherStatsFragments' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsJabbers, as defined in [RFC2819], then the 'etherStatsJabbers' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsCollisions, as defined in [RFC2819], then the 'etherStatsCollisions' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts64Octets, as defined in [RFC2819], then the 'etherStatsPkts64Octets' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts65to127Octets, as defined in [RFC2819], then the 'etherStatsPkts65to127Octets' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts128to255Octets, as defined in [RFC2819], then the 'etherStatsPkts128to255Octets' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts256to511Octets, as defined in [RFC2819], then the 'etherStatsPkts256to511Octets' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts512to1023Octets, as defined in [RFC2819], then the 'etherStatsPkts512to1023Octets' bit will be set. If the agent can perform sorting of interfaces according to the values of etherStatsPkts1024to1518Octets, as defined in [RFC2819], then the 'etherStatsPkts1024to1518Octets' bit will be set. If the agent can perform sorting of interfaces according to the values of dot1dTpPortInFrames, as defined in [RFC1493], then the 'dot1dTpPortInFrames' bit will be set. If the agent can perform sorting of interfaces according to the values of dot1dTpPortOutFrames, as defined in [RFC1493], then the 'dot1dTpPortOutFrames' bit will be set. If the agent can perform sorting of interfaces according to the values of dot1dTpPortInDiscards, as defined in [RFC1493], then the 'dot1dTpPortInDiscards' bit will be set.")
_InterfaceTopNControlTable_Object = MibTable
interfaceTopNControlTable = _InterfaceTopNControlTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2)
)
if mibBuilder.loadTexts:
    interfaceTopNControlTable.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNControlTable.setDescription("A table of control records for reports on the top `N' interfaces for the value or rate of a selected object. The number of entries depends on the configuration of the agent. The maximum number of entries is implementation dependent.")
_InterfaceTopNControlEntry_Object = MibTableRow
interfaceTopNControlEntry = _InterfaceTopNControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1)
)
interfaceTopNControlEntry.setIndexNames(
    (0, "INTERFACETOPN-MIB", "interfaceTopNControlIndex"),
)
if mibBuilder.loadTexts:
    interfaceTopNControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNControlEntry.setDescription("A set of parameters that control the creation of a report of the top N ports according to several metrics.")


class _InterfaceTopNControlIndex_Type(Integer32):
    """Custom type interfaceTopNControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_InterfaceTopNControlIndex_Type.__name__ = "Integer32"
_InterfaceTopNControlIndex_Object = MibTableColumn
interfaceTopNControlIndex = _InterfaceTopNControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 1),
    _InterfaceTopNControlIndex_Type()
)
interfaceTopNControlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    interfaceTopNControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNControlIndex.setDescription("An index that uniquely identifies an entry in the interfaceTopNControl table. Each such entry defines one top N report prepared for a probe.")


class _InterfaceTopNObjectVariable_Type(Integer32):
    """Custom type interfaceTopNObjectVariable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62,
              63,
              64,
              65,
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              73,
              74,
              75)
        )
    )
    namedValues = NamedValues(
        *(("ifInOctets", 0),
          ("ifInUcastPkts", 1),
          ("ifInNUcastPkts", 2),
          ("ifInDiscards", 3),
          ("ifInErrors", 4),
          ("ifInUnknownProtos", 5),
          ("ifOutOctets", 6),
          ("ifOutUcastPkts", 7),
          ("ifOutNUcastPkts", 8),
          ("ifOutDiscards", 9),
          ("ifOutErrors", 10),
          ("ifInMulticastPkts", 11),
          ("ifInBroadcastPkts", 12),
          ("ifOutMulticastPkts", 13),
          ("ifOutBroadcastPkts", 14),
          ("ifHCInOctets", 15),
          ("ifHCInUcastPkts", 16),
          ("ifHCInMulticastPkts", 17),
          ("ifHCInBroadcastPkts", 18),
          ("ifHCOutOctets", 19),
          ("ifHCOutUcastPkts", 20),
          ("ifHCOutMulticastPkts", 21),
          ("ifHCOutBroadcastPkts", 22),
          ("dot3StatsAlignmentErrors", 23),
          ("dot3StatsFCSErrors", 24),
          ("dot3StatsSingleCollisionFrames", 25),
          ("dot3StatsMultipleCollisionFrames", 26),
          ("dot3StatsSQETestErrors", 27),
          ("dot3StatsDeferredTransmissions", 28),
          ("dot3StatsLateCollisions", 29),
          ("dot3StatsExcessiveCollisions", 30),
          ("dot3StatsInternalMacTxErrors", 31),
          ("dot3StatsCarrierSenseErrors", 32),
          ("dot3StatsFrameTooLongs", 33),
          ("dot3StatsInternalMacRxErrors", 34),
          ("dot3StatsSymbolErrors", 35),
          ("dot3InPauseFrames", 36),
          ("dot3OutPauseFrames", 37),
          ("dot5StatsLineErrors", 38),
          ("dot5StatsBurstErrors", 39),
          ("dot5StatsACErrors", 40),
          ("dot5StatsAbortTransErrors", 41),
          ("dot5StatsInternalErrors", 42),
          ("dot5StatsLostFrameErrors", 43),
          ("dot5StatsReceiveCongestions", 44),
          ("dot5StatsFrameCopiedErrors", 45),
          ("dot5StatsTokenErrors", 46),
          ("dot5StatsSoftErrors", 47),
          ("dot5StatsHardErrors", 48),
          ("dot5StatsSignalLoss", 49),
          ("dot5StatsTransmitBeacons", 50),
          ("dot5StatsRecoverys", 51),
          ("dot5StatsLobeWires", 52),
          ("dot5StatsRemoves", 53),
          ("dot5StatsSingles", 54),
          ("dot5StatsFreqErrors", 55),
          ("etherStatsDropEvents", 56),
          ("etherStatsOctets", 57),
          ("etherStatsPkts", 58),
          ("etherStatsBroadcastPkts", 59),
          ("etherStatsMulticastPkts", 60),
          ("etherStatsCRCAlignErrors", 61),
          ("etherStatsUndersizePkts", 62),
          ("etherStatsOversizePkts", 63),
          ("etherStatsFragments", 64),
          ("etherStatsJabbers", 65),
          ("etherStatsCollisions", 66),
          ("etherStatsPkts64Octets", 67),
          ("etherStatsPkts65to127Octets", 68),
          ("etherStatsPkts128to255Octets", 69),
          ("etherStatsPkts256to511Octets", 70),
          ("etherStatsPkts512to1023Octets", 71),
          ("etherStatsPkts1024to1518Octets", 72),
          ("dot1dTpPortInFrames", 73),
          ("dot1dTpPortOutFrames", 74),
          ("dot1dTpPortInDiscards", 75))
    )


_InterfaceTopNObjectVariable_Type.__name__ = "Integer32"
_InterfaceTopNObjectVariable_Object = MibTableColumn
interfaceTopNObjectVariable = _InterfaceTopNObjectVariable_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 2),
    _InterfaceTopNObjectVariable_Type()
)
interfaceTopNObjectVariable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNObjectVariable.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNObjectVariable.setDescription("The particular variable to be sampled. Values between 0 and 22, point to MIB objects defined in IF-MIB [RFC2863]. Values between 23 and 37, point to MIB objects defined in EtherLike-MIB [RFC2665]. Values between 38 and 55, point to MIB objects defined in TOKENRING-MIB [RFC1748]. Values between 56 and 72, point to MIB objects defined in RMON-MIB [RFC2819]. Values between 73 and 75, point to MIB objects defined in BRIDGE-MIB [RFC1493]. Because SNMP access control is articulated entirely in terms of the contents of MIB views, no access control mechanism exists that can restrict the value of this object to identify only those objects that exist in a particular MIB view. Because there is thus no acceptable means of restricting the read access that could be obtained through the TopN mechanism, the probe must only grant write access to this object in those views that have read access to all objects on the probe. During a set operation, if the supplied variable name is not available in the selected MIB view, or does not conform the other conditions mentioned above, a badValue error must be returned. This object may not be modified if the associated interfaceTopNControlStatus object is equal to active(1).")


class _InterfaceTopNObjectSampleType_Type(Integer32):
    """Custom type interfaceTopNObjectSampleType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("absoluteValue", 1),
          ("deltaValue", 2),
          ("bandwidthPercentage", 3))
    )


_InterfaceTopNObjectSampleType_Type.__name__ = "Integer32"
_InterfaceTopNObjectSampleType_Object = MibTableColumn
interfaceTopNObjectSampleType = _InterfaceTopNObjectSampleType_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 3),
    _InterfaceTopNObjectSampleType_Type()
)
interfaceTopNObjectSampleType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNObjectSampleType.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNObjectSampleType.setDescription("The method of sampling the selected variable for storage in the interfaceTopNTable. If the value of this object is absoluteValue(1), the value of the selected variable will be copied directly into the topNValue. If the value of this object is deltaValue(2), the value of the selected variable at the last sample will be subtracted from the current value, and the difference will be stored in topNValue. If the value of this object is bandwidthPercentage(3), the agent records the total number of octets sent over an interval divided by the total number of octets that represent '100% bandwidth' for that interface. This ratio is multiplied by 1000 to retain a 3 digit integer (0..1000) in units of 'tenth of one percent'. This type of computation is accurate for the octet counters. The usage of this option with respect to packets or error counters is not recommended. This object may not be modified if the associated interfaceTopNControlStatus object is equal to active(1).")
_InterfaceTopNNormalizationReq_Type = TruthValue
_InterfaceTopNNormalizationReq_Object = MibTableColumn
interfaceTopNNormalizationReq = _InterfaceTopNNormalizationReq_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 4),
    _InterfaceTopNNormalizationReq_Type()
)
interfaceTopNNormalizationReq.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNNormalizationReq.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNNormalizationReq.setDescription("This object indicates whether normalization is required in the computation of the selected value. If the value of this object is 'true', the value of the selected variable will be multiplied by a factor equal to the interfaceTopNNormalizationFactor divided by the value of effective speed of the interface If the value of this object is 'false', the value of the selected variable will be taken 'as is' in the TopN computation. If the value of the object interfaceTopNSampleType is bandwidthPercentage(3), the object interfaceTopNNormalizationReq cannot take the value 'true'. The value of this object MUST be false if the effective speed of the interface sub-layer as determined from ifSpeed is zero. This conforms to the ifSpeed definition in [RFC2863]for a sub-layer that has no concept of bandwidth. This object may not be modified if the associated interfaceTopNControlStatus object is equal to active(1).")


class _InterfaceTopNNormalizationFactor_Type(Integer32):
    """Custom type interfaceTopNNormalizationFactor based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_InterfaceTopNNormalizationFactor_Type.__name__ = "Integer32"
_InterfaceTopNNormalizationFactor_Object = MibTableColumn
interfaceTopNNormalizationFactor = _InterfaceTopNNormalizationFactor_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 5),
    _InterfaceTopNNormalizationFactor_Type()
)
interfaceTopNNormalizationFactor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNNormalizationFactor.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNNormalizationFactor.setDescription("The value used for normalization if interfaceTopNNormalizationReq has the value 'true'. Example: The following set of values is applied to a device with multiple Ethernet interfaces running at 10 Mbps, 100 Mbps, and 1 Gbps. interfaceTopNObjectVariable = 'ifInOctets' interfaceTopNObjectSampleType = 'deltaValue' interfaceTopNNormalizationReq = 'true' interfaceTopNNormalizationFactor = 1000000000 Applying this set of values will result in the sampled delta values to be multiplied by 100 for the 10 Mbps interfaces, and by 10 for the 100 Mbps interfaces, while the sample values for the 1 Gbps interface are left unchanged. The effective speed of the interface is taken from the value of ifSpeed for each interface, if ifSpeed is less than 4,294,967,295, or from ifHighSpeed multiplied by 1,000,000 otherwise. At row creation the agent SHOULD set the value of this object to the effective speed of the interface.")


class _InterfaceTopNTimeRemaining_Type(Integer32):
    """Custom type interfaceTopNTimeRemaining based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_InterfaceTopNTimeRemaining_Type.__name__ = "Integer32"
_InterfaceTopNTimeRemaining_Object = MibTableColumn
interfaceTopNTimeRemaining = _InterfaceTopNTimeRemaining_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 6),
    _InterfaceTopNTimeRemaining_Type()
)
interfaceTopNTimeRemaining.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNTimeRemaining.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNTimeRemaining.setDescription("The number of seconds left in the report currently being collected. When this object is modified by the management station, a new collection is started, possibly aborting a currently running report. The new value is used as the requested duration of this report, which is loaded into the associated interfaceTopNDuration object. When this object is set to a non-zero value, any associated interfaceTopNEntries shall be made inaccessible by the agent. While the value of this object is non-zero, it decrements by one per second until it reaches zero. During this time, all associated interfaceTopNEntries shall remain inaccessible. At the time that this object decrements to zero, the report is made accessible in the interfaceTopNTable. Thus, the interfaceTopN table needs to be created only at the end of the collection interval. If the value of this object is set to zero while the associated report is running, the running report is aborted and no associated interfaceTopNEntries are created.")


class _InterfaceTopNDuration_Type(Integer32):
    """Custom type interfaceTopNDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_InterfaceTopNDuration_Type.__name__ = "Integer32"
_InterfaceTopNDuration_Object = MibTableColumn
interfaceTopNDuration = _InterfaceTopNDuration_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 7),
    _InterfaceTopNDuration_Type()
)
interfaceTopNDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNDuration.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNDuration.setDescription("The number of seconds that this report has collected during the last sampling interval, or if this report is currently being collected, the number of seconds that this report is being collected during this sampling interval. When the associated interfaceTopNTimeRemaining object is set, this object shall be set by the agent to the same value and shall not be modified until the next time the interfaceTopNTimeRemaining is set. This value shall be zero if no reports have been requested for this interfaceTopNControlEntry.")


class _InterfaceTopNRequestedSize_Type(Integer32):
    """Custom type interfaceTopNRequestedSize based on Integer32"""
    defaultValue = 10


_InterfaceTopNRequestedSize_Type.__name__ = "Integer32"
_InterfaceTopNRequestedSize_Object = MibTableColumn
interfaceTopNRequestedSize = _InterfaceTopNRequestedSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 8),
    _InterfaceTopNRequestedSize_Type()
)
interfaceTopNRequestedSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNRequestedSize.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNRequestedSize.setDescription("The maximum number of interfaces requested for the Top N Table. When this object is created or modified, the agent should set interfaceTopNGrantedSize as close to this object as is possible for the particular implementation and available resources.")


class _InterfaceTopNGrantedSize_Type(Integer32):
    """Custom type interfaceTopNGrantedSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_InterfaceTopNGrantedSize_Type.__name__ = "Integer32"
_InterfaceTopNGrantedSize_Object = MibTableColumn
interfaceTopNGrantedSize = _InterfaceTopNGrantedSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 9),
    _InterfaceTopNGrantedSize_Type()
)
interfaceTopNGrantedSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNGrantedSize.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNGrantedSize.setDescription("The maximum number of interfaces in the top N table. When the associated interfaceTopNRequestedSize object is created or modified, the agent should set this object as closely to the requested value as is possible for the particular implementation and available resources. The agent must not lower this value except as a result of a set to the associated interfaceTopNRequestedSize object.")
_InterfaceTopNStartTime_Type = TimeStamp
_InterfaceTopNStartTime_Object = MibTableColumn
interfaceTopNStartTime = _InterfaceTopNStartTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 10),
    _InterfaceTopNStartTime_Type()
)
interfaceTopNStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNStartTime.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNStartTime.setDescription("The value of sysUpTime when this top N report was last started. In other words, this is the time that the associated interfaceTopNTimeRemaining object was modified to start the requested report. If the report has not yet been started, the value of this object is zero.")
_InterfaceTopNOwner_Type = OwnerString
_InterfaceTopNOwner_Object = MibTableColumn
interfaceTopNOwner = _InterfaceTopNOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 11),
    _InterfaceTopNOwner_Type()
)
interfaceTopNOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNOwner.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNOwner.setDescription("The entity that configured this entry and is using the resources assigned to it.")
_InterfaceTopNLastCompletionTime_Type = TimeStamp
_InterfaceTopNLastCompletionTime_Object = MibTableColumn
interfaceTopNLastCompletionTime = _InterfaceTopNLastCompletionTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 12),
    _InterfaceTopNLastCompletionTime_Type()
)
interfaceTopNLastCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNLastCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNLastCompletionTime.setDescription("The value of sysUpTime when this top N report was last completed. If no report was yet completed, the value of this object is zero.")
_InterfaceTopNRowStatus_Type = RowStatus
_InterfaceTopNRowStatus_Object = MibTableColumn
interfaceTopNRowStatus = _InterfaceTopNRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 2, 1, 13),
    _InterfaceTopNRowStatus_Type()
)
interfaceTopNRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    interfaceTopNRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNRowStatus.setDescription("The status of this row. If the value of this object is not equal to active(1), all associated entries in the interfaceTopNTable shall be deleted by the agent.")
_InterfaceTopNTable_Object = MibTable
interfaceTopNTable = _InterfaceTopNTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 3)
)
if mibBuilder.loadTexts:
    interfaceTopNTable.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNTable.setDescription("A table of reports for the top `N' ports based on setting of associated control table entries. The maximum number of entries depends on the number of entries in table interfaceTopNControlTable and the value of object interfaceTopNGrantedSize for each entry. For each entry in the interfaceTopNControlTable, interfaces with the highest value of interfaceTopNValue shall be placed in this table in decreasing order of that rate until there is no more room or until there are no more ports.")
_InterfaceTopNEntry_Object = MibTableRow
interfaceTopNEntry = _InterfaceTopNEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 3, 1)
)
interfaceTopNEntry.setIndexNames(
    (0, "INTERFACETOPN-MIB", "interfaceTopNControlIndex"),
    (0, "INTERFACETOPN-MIB", "interfaceTopNIndex"),
)
if mibBuilder.loadTexts:
    interfaceTopNEntry.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNEntry.setDescription("A set of statistics for an interface that is part of a top N report.")


class _InterfaceTopNIndex_Type(Integer32):
    """Custom type interfaceTopNIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_InterfaceTopNIndex_Type.__name__ = "Integer32"
_InterfaceTopNIndex_Object = MibTableColumn
interfaceTopNIndex = _InterfaceTopNIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 3, 1, 1),
    _InterfaceTopNIndex_Type()
)
interfaceTopNIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    interfaceTopNIndex.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNIndex.setDescription("An index that uniquely identifies an entry in the interfaceTopN table among those in the same report. This index is between 1 and N, where N is the number of entries in this report. Increasing values of interfaceTopNIndex shall be assigned to entries with decreasing values of interfaceTopNValue or interfaceTopNValue64, whichever applies, until index N is assigned to the entry with the lowest value of interfaceTopNValue / interfaceTopNValue64 or there are no more interfaceTopNEntries. No ports are included in a report where their value of interfaceTopNValue would be zero.")


class _InterfaceTopNDataSourceIndex_Type(Integer32):
    """Custom type interfaceTopNDataSourceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_InterfaceTopNDataSourceIndex_Type.__name__ = "Integer32"
_InterfaceTopNDataSourceIndex_Object = MibTableColumn
interfaceTopNDataSourceIndex = _InterfaceTopNDataSourceIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 3, 1, 2),
    _InterfaceTopNDataSourceIndex_Type()
)
interfaceTopNDataSourceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNDataSourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNDataSourceIndex.setDescription("This object identifies the index corresponding to the dataSource for this entry. For sorted values of variables belonging to the IF-MIB, EtherLike-MIB or TOKENRING-MIB, this value equals the ifIndex of the interface. For sorted values of variables belonging to the RMON-MIB, this value equals the interface corresponding to the data source, pointed to by the value of etherStatsDataSource. For sorted values of variables belonging to the BRIDGE-MIB, this value equals the interface corresponding to the bridge port, pointed to by the value of dot1dBasePortIfIndex.")
_InterfaceTopNValue_Type = Gauge32
_InterfaceTopNValue_Object = MibTableColumn
interfaceTopNValue = _InterfaceTopNValue_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 3, 1, 3),
    _InterfaceTopNValue_Type()
)
interfaceTopNValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNValue.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNValue.setDescription("The value at the end of the sampling interval, or the amount of change in the selected variable during this sampling interval for the identified interface. The selected variable is that interfaces's instance of the object selected by interfaceTopNObjectVariable. This value may be normalized if interfaceTopNNormalization required equals 'true'. This value of this object will be computed for all cases when interfaceTopNObjectVariable points to a 32-bit counter or Gauge or when interfaceTopNObjectSampleType equals bandwidthPercentage(3), and will be zero for all other cases.")
_InterfaceTopNValue64_Type = CounterBasedGauge64
_InterfaceTopNValue64_Object = MibTableColumn
interfaceTopNValue64 = _InterfaceTopNValue64_Object(
    (1, 3, 6, 1, 2, 1, 16, 27, 1, 3, 1, 4),
    _InterfaceTopNValue64_Type()
)
interfaceTopNValue64.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    interfaceTopNValue64.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNValue64.setDescription("The value at the end of the sampling interval, or the amount of change in the selected variable during this sampling interval for the identified interface. The selected variable is that interfaces's instance of the object selected by interfaceTopNObjectVariable. This value may be normalized if interfaceTopNNormalization required equals 'true'. This value of this object will be computed for all cases when interfaceTopNObjectVariable points to a 64-bit counter, and will be zero for all other cases.")
_InterfaceTopNNotifications_ObjectIdentity = ObjectIdentity
interfaceTopNNotifications = _InterfaceTopNNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 27, 2)
)
_InterfaceTopNConformance_ObjectIdentity = ObjectIdentity
interfaceTopNConformance = _InterfaceTopNConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 27, 3)
)
_InterfaceTopNCompliances_ObjectIdentity = ObjectIdentity
interfaceTopNCompliances = _InterfaceTopNCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 27, 3, 1)
)
_InterfaceTopNGroups_ObjectIdentity = ObjectIdentity
interfaceTopNGroups = _InterfaceTopNGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 27, 3, 2)
)

# Managed Objects groups

interfaceTopNGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 27, 3, 2, 1)
)
interfaceTopNGroup.setObjects(
      *(("INTERFACETOPN-MIB", "interfaceTopNCaps"),
        ("INTERFACETOPN-MIB", "interfaceTopNObjectVariable"),
        ("INTERFACETOPN-MIB", "interfaceTopNObjectSampleType"),
        ("INTERFACETOPN-MIB", "interfaceTopNNormalizationReq"),
        ("INTERFACETOPN-MIB", "interfaceTopNNormalizationFactor"),
        ("INTERFACETOPN-MIB", "interfaceTopNTimeRemaining"),
        ("INTERFACETOPN-MIB", "interfaceTopNDuration"),
        ("INTERFACETOPN-MIB", "interfaceTopNRequestedSize"),
        ("INTERFACETOPN-MIB", "interfaceTopNGrantedSize"),
        ("INTERFACETOPN-MIB", "interfaceTopNStartTime"),
        ("INTERFACETOPN-MIB", "interfaceTopNOwner"),
        ("INTERFACETOPN-MIB", "interfaceTopNLastCompletionTime"),
        ("INTERFACETOPN-MIB", "interfaceTopNRowStatus"),
        ("INTERFACETOPN-MIB", "interfaceTopNDataSourceIndex"),
        ("INTERFACETOPN-MIB", "interfaceTopNValue"),
        ("INTERFACETOPN-MIB", "interfaceTopNValue64"))
)
if mibBuilder.loadTexts:
    interfaceTopNGroup.setStatus("current")
if mibBuilder.loadTexts:
    interfaceTopNGroup.setDescription("A collection of objects providing interfaceTopN data for a multiple interfaces device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

interfaceTopNCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 16, 27, 3, 1, 1)
)
interfaceTopNCompliance.setObjects(
    ("INTERFACETOPN-MIB", "interfaceTopNGroup")
)
if mibBuilder.loadTexts:
    interfaceTopNCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    interfaceTopNCompliance.setDescription("Describes the requirements for conformance to the InterfaceTopN MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "INTERFACETOPN-MIB",
    **{"interfaceTopNMIB": interfaceTopNMIB,
       "interfaceTopNObjects": interfaceTopNObjects,
       "interfaceTopNCaps": interfaceTopNCaps,
       "interfaceTopNControlTable": interfaceTopNControlTable,
       "interfaceTopNControlEntry": interfaceTopNControlEntry,
       "interfaceTopNControlIndex": interfaceTopNControlIndex,
       "interfaceTopNObjectVariable": interfaceTopNObjectVariable,
       "interfaceTopNObjectSampleType": interfaceTopNObjectSampleType,
       "interfaceTopNNormalizationReq": interfaceTopNNormalizationReq,
       "interfaceTopNNormalizationFactor": interfaceTopNNormalizationFactor,
       "interfaceTopNTimeRemaining": interfaceTopNTimeRemaining,
       "interfaceTopNDuration": interfaceTopNDuration,
       "interfaceTopNRequestedSize": interfaceTopNRequestedSize,
       "interfaceTopNGrantedSize": interfaceTopNGrantedSize,
       "interfaceTopNStartTime": interfaceTopNStartTime,
       "interfaceTopNOwner": interfaceTopNOwner,
       "interfaceTopNLastCompletionTime": interfaceTopNLastCompletionTime,
       "interfaceTopNRowStatus": interfaceTopNRowStatus,
       "interfaceTopNTable": interfaceTopNTable,
       "interfaceTopNEntry": interfaceTopNEntry,
       "interfaceTopNIndex": interfaceTopNIndex,
       "interfaceTopNDataSourceIndex": interfaceTopNDataSourceIndex,
       "interfaceTopNValue": interfaceTopNValue,
       "interfaceTopNValue64": interfaceTopNValue64,
       "interfaceTopNNotifications": interfaceTopNNotifications,
       "interfaceTopNConformance": interfaceTopNConformance,
       "interfaceTopNCompliances": interfaceTopNCompliances,
       "interfaceTopNCompliance": interfaceTopNCompliance,
       "interfaceTopNGroups": interfaceTopNGroups,
       "interfaceTopNGroup": interfaceTopNGroup}
)
