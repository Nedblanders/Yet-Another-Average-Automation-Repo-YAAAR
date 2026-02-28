# SNMP MIB module (CISCO-ENTITY-QFP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-QFP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:37 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoEntityQfpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715)
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMIB.setRevisions(
        ("2014-06-18 00:00",
         "2012-06-06 00:00",
         "2009-12-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityQfpMIB.setLastUpdated("201406180000Z")
if mibBuilder.loadTexts:
    ciscoEntityQfpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityQfpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityQfpMIB.setDescription("This MIB module defines managed objects that facilitate the management of Quantum Flow Processors (QFP), which are listed in the ENTITY-MIB (RFC 4133) entPhysicalTable as an entPhysicalClass of 'cpu'. The Quantum Flow Processors (QFP) technology is an architecture family developed by Cisco, which has fully integrated and programmable networking chip set that controls different functions of a system such as packet forwarding. This module contains objects to monitor various QFP statistics such as system, utilization, memory, etc. The utilization statistics can be used for future capacity planning. The calculation of this statistics may vary by devices which host QFPs, hence the user must refer to the specific device document of interest for the exact method of calculation. The utilization statistics have the following terminology. o Input - Communication channel where packets arrive on the QFP. o Output - Communication channel where packets leave the QFP. o Priority - A classification applied to packets indicating they should be treated with greater urgency. o Non-Priority - A classification applied to packets indicating they should be treated with lesser urgency. o Processing Load - The percentage of time over some interval that the QFP has spent forwarding packets, relative to the total time spent both forwarding packets and being idle.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoQfpPacketRate(TextualConvention, Counter64):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "An estimate of throughput in units of packets per second. The CiscoQfpPacketRate type represents a non-negative integer, which may increase or decrease, but shall never exceed a maximum value, nor fall below a minimum value of Counter64. The Counter64 syntax is used for encoding rules."


class CiscoQfpBitRate(TextualConvention, Counter64):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "An estimate of throughput in units of bits per second. The CiscoQfpBitRate type represents a non-negative integer, which may increase or decrease, but shall never exceed a maximum value, nor fall below a minimum value of Counter64. The Counter64 syntax is used for encoding rules."


class CiscoQfpTimeInterval(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("fiveSeconds", 1),
          ("oneMinute", 2),
          ("fiveMinutes", 3),
          ("sixtyMinutes", 4))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value describing the available interval values for which the periodic statistics are to be collected. fiveSeconds (1) - Interval to collect last 5 seconds statistics oneMinute(2) - Interval to collect last 1 minute statistics fiveMinutes(3) - Interval to collect last 5 minutes statistics sixtyMinutes(4) - Interval to collect last 60 minutes statistics"


class CiscoQfpMemoryResource(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("dram", 1)
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value describing various memory resources used by the QFP. dram (1) - Dynamic Random Access Memory (DRAM) memory resource"


# MIB Managed Objects in the order of their OIDs

_CiscoEntityQfpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEntityQfpMIBNotifs = _CiscoEntityQfpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 0)
)
_CiscoEntityQfpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityQfpMIBObjects = _CiscoEntityQfpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1)
)
_CiscoEntityQfp_ObjectIdentity = ObjectIdentity
ciscoEntityQfp = _CiscoEntityQfp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1)
)
_CeqfpSystemTable_Object = MibTable
ceqfpSystemTable = _CeqfpSystemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ceqfpSystemTable.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpSystemTable.setDescription("This table maintains the QFP system information for each QFP physical entity. An agent creates a conceptual row to this table corresponding to a QFP physical entity upon detection of a physical entity supporting the QFP system information. An agent destroys a conceptual row from this table corresponding to a QFP physical entity upon removal of the QFP host physical entity.")
_CeqfpSystemEntry_Object = MibTableRow
ceqfpSystemEntry = _CeqfpSystemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 1, 1)
)
ceqfpSystemEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceqfpSystemEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpSystemEntry.setDescription("A conceptual row in the ceqfpSystemTable. There is an entry in this table for each QFP entity, as defined by a value of entPhysicalIndex.")


class _CeqfpSystemTrafficDirection_Type(Integer32):
    """Custom type ceqfpSystemTrafficDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ingress", 2),
          ("egress", 3),
          ("both", 4))
    )


_CeqfpSystemTrafficDirection_Type.__name__ = "Integer32"
_CeqfpSystemTrafficDirection_Object = MibTableColumn
ceqfpSystemTrafficDirection = _CeqfpSystemTrafficDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 1, 1, 1),
    _CeqfpSystemTrafficDirection_Type()
)
ceqfpSystemTrafficDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpSystemTrafficDirection.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpSystemTrafficDirection.setDescription("This object represents the traffic direction that this QFP is assigned to process. The enumerated values are described below. none (1) - The QFP is not assigned to processes any traffic yet ingress (2) - The QFP processes inbound traffic egress (3) - The QFP processes outbound traffic both (4) - The QFP processes both inbound and outbound traffic")


class _CeqfpSystemState_Type(Integer32):
    """Custom type ceqfpSystemState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("reset", 2),
          ("init", 3),
          ("active", 4),
          ("activeSolo", 5),
          ("standby", 6),
          ("hotStandby", 7))
    )


_CeqfpSystemState_Type.__name__ = "Integer32"
_CeqfpSystemState_Object = MibTableColumn
ceqfpSystemState = _CeqfpSystemState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 1, 1, 2),
    _CeqfpSystemState_Type()
)
ceqfpSystemState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpSystemState.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpSystemState.setDescription("This object represents the current QFP state. The enumerated values are described below. unknown (1) - The state of the QFP is unknown reset (2) - The QFP is reset init (3) - The QFP is being initialized active (4) - The QFP is active in a system with redundant QFP activeSolo (5) - The QFP is active and there is no redundant QFP in the system standby (6) - The QFP is standby in a redundant system. hotStandby (7) - The QFP is standby and synchronized with active, so that a switchover in this state will preserve state of the active. Stateful datapath features are synchronized between the active QFP and standby QFP")
_CeqfpNumberSystemLoads_Type = Counter32
_CeqfpNumberSystemLoads_Object = MibTableColumn
ceqfpNumberSystemLoads = _CeqfpNumberSystemLoads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 1, 1, 3),
    _CeqfpNumberSystemLoads_Type()
)
ceqfpNumberSystemLoads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpNumberSystemLoads.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpNumberSystemLoads.setDescription("This object represents the number of times the QFP is loaded, since the QFP host is up.")
_CeqfpSystemLastLoadTime_Type = DateAndTime
_CeqfpSystemLastLoadTime_Object = MibTableColumn
ceqfpSystemLastLoadTime = _CeqfpSystemLastLoadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 1, 1, 4),
    _CeqfpSystemLastLoadTime_Type()
)
ceqfpSystemLastLoadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpSystemLastLoadTime.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpSystemLastLoadTime.setDescription("This object represents the QFP last load time.")


class _CeqfpFiveSecondUtilAlgo_Type(Integer32):
    """Custom type ceqfpFiveSecondUtilAlgo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("fiveSecSample", 2))
    )


_CeqfpFiveSecondUtilAlgo_Type.__name__ = "Integer32"
_CeqfpFiveSecondUtilAlgo_Object = MibScalar
ceqfpFiveSecondUtilAlgo = _CeqfpFiveSecondUtilAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 2),
    _CeqfpFiveSecondUtilAlgo_Type()
)
ceqfpFiveSecondUtilAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpFiveSecondUtilAlgo.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpFiveSecondUtilAlgo.setDescription("This objects represents the method used to calculate 5 Second interval utilization data. The enumerated values are described below. unknown (1) - The calculation method is unknown fiveSecSample (2) - The value is calculated based on the last 5 second sampling period of utilization data.")


class _CeqfpOneMinuteUtilAlgo_Type(Integer32):
    """Custom type ceqfpOneMinuteUtilAlgo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("fiveSecSMA", 2))
    )


_CeqfpOneMinuteUtilAlgo_Type.__name__ = "Integer32"
_CeqfpOneMinuteUtilAlgo_Object = MibScalar
ceqfpOneMinuteUtilAlgo = _CeqfpOneMinuteUtilAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 3),
    _CeqfpOneMinuteUtilAlgo_Type()
)
ceqfpOneMinuteUtilAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpOneMinuteUtilAlgo.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpOneMinuteUtilAlgo.setDescription("This objects represents the method used to calculate 1 Minute interval utilization data. The enumerated values are described below. unknown (1) - The calculation method is unknown fiveSecSMA (2) - The value is calculated using Simple Moving Average of last 12 five seconds utilization data.")


class _CeqfpFiveMinutesUtilAlgo_Type(Integer32):
    """Custom type ceqfpFiveMinutesUtilAlgo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("fiveSecSMA", 2))
    )


_CeqfpFiveMinutesUtilAlgo_Type.__name__ = "Integer32"
_CeqfpFiveMinutesUtilAlgo_Object = MibScalar
ceqfpFiveMinutesUtilAlgo = _CeqfpFiveMinutesUtilAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 4),
    _CeqfpFiveMinutesUtilAlgo_Type()
)
ceqfpFiveMinutesUtilAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpFiveMinutesUtilAlgo.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpFiveMinutesUtilAlgo.setDescription("This objects represents the method used to calculate 5 Minutes interval utilization data. The enumerated values are described below. unknown (1) - The calculation method is unknown fiveSecSMA (2) - The value is calculated using Simple Moving Average of last 60 five seconds utilization data.")


class _CeqfpSixtyMinutesUtilAlgo_Type(Integer32):
    """Custom type ceqfpSixtyMinutesUtilAlgo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("fiveSecSMA", 2))
    )


_CeqfpSixtyMinutesUtilAlgo_Type.__name__ = "Integer32"
_CeqfpSixtyMinutesUtilAlgo_Object = MibScalar
ceqfpSixtyMinutesUtilAlgo = _CeqfpSixtyMinutesUtilAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 5),
    _CeqfpSixtyMinutesUtilAlgo_Type()
)
ceqfpSixtyMinutesUtilAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpSixtyMinutesUtilAlgo.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpSixtyMinutesUtilAlgo.setDescription("This objects represents the method used to calculate 60 Minutes interval utilization data. The enumerated values are described below. unknown (1) - The calculation method is unknown fiveSecSMA (1) - The value is calculated using Simple Moving Average of last 720 five seconds utilization data.")
_CeqfpUtilizationTable_Object = MibTable
ceqfpUtilizationTable = _CeqfpUtilizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ceqfpUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilizationTable.setDescription("This table maintains the utilization statistics collected by each QFP physical entity at various time interval such as last 5 seconds, 1 minute, etc. An agent creates a conceptual row to this table corresponding to a QFP physical entity for a time interval upon detection of a physical entity supporting the utilization statistics for a time interval. The agent destroys a conceptual row from this table corresponding to a QFP physical entity for a time interval upon removal of the QFP host physical entity or it does not receive the utilization statistics update for a certain time period. The time period to wait before deleting an entry from this table would be the discretion of the supporting device.")
_CeqfpUtilizationEntry_Object = MibTableRow
ceqfpUtilizationEntry = _CeqfpUtilizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1)
)
ceqfpUtilizationEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-QFP-MIB", "ceqfpUtilTimeInterval"),
)
if mibBuilder.loadTexts:
    ceqfpUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilizationEntry.setDescription("A conceptual row in the ceqfpUtilizationTable. There is an entry in this table for each QFP entity by a value of entPhysicalIndex and the supported time interval by a value of ceqfpUtilTimeInterval. The method of utilization data calculation for each interval period can be identified through the respective interval scalar objects. For example the utilizaiton data calculation method for 'fiveSecond' interval can be identified by ceqfpFiveSecondUtilAlgo.")
_CeqfpUtilTimeInterval_Type = CiscoQfpTimeInterval
_CeqfpUtilTimeInterval_Object = MibTableColumn
ceqfpUtilTimeInterval = _CeqfpUtilTimeInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 1),
    _CeqfpUtilTimeInterval_Type()
)
ceqfpUtilTimeInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceqfpUtilTimeInterval.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilTimeInterval.setDescription("This object identifies the time interval for which the utilization statistics being collected. The interval values can be 5 second, 1 minute, etc. as specified in the CiscoQfpTimeInterval.")
_CeqfpUtilInputPriorityPktRate_Type = CiscoQfpPacketRate
_CeqfpUtilInputPriorityPktRate_Object = MibTableColumn
ceqfpUtilInputPriorityPktRate = _CeqfpUtilInputPriorityPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 2),
    _CeqfpUtilInputPriorityPktRate_Type()
)
ceqfpUtilInputPriorityPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilInputPriorityPktRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilInputPriorityPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    ceqfpUtilInputPriorityPktRate.setDescription("This object represents the QFP input channel priority packet rate during this interval.")
_CeqfpUtilInputPriorityBitRate_Type = CiscoQfpBitRate
_CeqfpUtilInputPriorityBitRate_Object = MibTableColumn
ceqfpUtilInputPriorityBitRate = _CeqfpUtilInputPriorityBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 3),
    _CeqfpUtilInputPriorityBitRate_Type()
)
ceqfpUtilInputPriorityBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilInputPriorityBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilInputPriorityBitRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpUtilInputPriorityBitRate.setDescription("This object represents the QFP input channel priority bit rate during this interval.")
_CeqfpUtilInputNonPriorityPktRate_Type = CiscoQfpPacketRate
_CeqfpUtilInputNonPriorityPktRate_Object = MibTableColumn
ceqfpUtilInputNonPriorityPktRate = _CeqfpUtilInputNonPriorityPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 4),
    _CeqfpUtilInputNonPriorityPktRate_Type()
)
ceqfpUtilInputNonPriorityPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilInputNonPriorityPktRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilInputNonPriorityPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    ceqfpUtilInputNonPriorityPktRate.setDescription("This object represents the QFP input channel non-priority packet rate during this interval.")
_CeqfpUtilInputNonPriorityBitRate_Type = CiscoQfpBitRate
_CeqfpUtilInputNonPriorityBitRate_Object = MibTableColumn
ceqfpUtilInputNonPriorityBitRate = _CeqfpUtilInputNonPriorityBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 5),
    _CeqfpUtilInputNonPriorityBitRate_Type()
)
ceqfpUtilInputNonPriorityBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilInputNonPriorityBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilInputNonPriorityBitRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpUtilInputNonPriorityBitRate.setDescription("This object represents the QFP input channel non-priority bit rate during this interval.")
_CeqfpUtilInputTotalPktRate_Type = CiscoQfpPacketRate
_CeqfpUtilInputTotalPktRate_Object = MibTableColumn
ceqfpUtilInputTotalPktRate = _CeqfpUtilInputTotalPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 6),
    _CeqfpUtilInputTotalPktRate_Type()
)
ceqfpUtilInputTotalPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilInputTotalPktRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilInputTotalPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    ceqfpUtilInputTotalPktRate.setDescription("This object represents the QFP input channel total packet rate during this interval, which includes both priority and non-priority input packet rate.")
_CeqfpUtilInputTotalBitRate_Type = CiscoQfpBitRate
_CeqfpUtilInputTotalBitRate_Object = MibTableColumn
ceqfpUtilInputTotalBitRate = _CeqfpUtilInputTotalBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 7),
    _CeqfpUtilInputTotalBitRate_Type()
)
ceqfpUtilInputTotalBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilInputTotalBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilInputTotalBitRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpUtilInputTotalBitRate.setDescription("This object represents the QFP input channel total bit rate during this interval, which includes both priority and non-priority input bit rate.")
_CeqfpUtilOutputPriorityPktRate_Type = CiscoQfpPacketRate
_CeqfpUtilOutputPriorityPktRate_Object = MibTableColumn
ceqfpUtilOutputPriorityPktRate = _CeqfpUtilOutputPriorityPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 8),
    _CeqfpUtilOutputPriorityPktRate_Type()
)
ceqfpUtilOutputPriorityPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilOutputPriorityPktRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilOutputPriorityPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    ceqfpUtilOutputPriorityPktRate.setDescription("This object represents the QFP output channel priority packet rate during this interval.")
_CeqfpUtilOutputPriorityBitRate_Type = CiscoQfpBitRate
_CeqfpUtilOutputPriorityBitRate_Object = MibTableColumn
ceqfpUtilOutputPriorityBitRate = _CeqfpUtilOutputPriorityBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 9),
    _CeqfpUtilOutputPriorityBitRate_Type()
)
ceqfpUtilOutputPriorityBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilOutputPriorityBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilOutputPriorityBitRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpUtilOutputPriorityBitRate.setDescription("This object represents the QFP output channel priority bit rate during this interval.")
_CeqfpUtilOutputNonPriorityPktRate_Type = CiscoQfpPacketRate
_CeqfpUtilOutputNonPriorityPktRate_Object = MibTableColumn
ceqfpUtilOutputNonPriorityPktRate = _CeqfpUtilOutputNonPriorityPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 10),
    _CeqfpUtilOutputNonPriorityPktRate_Type()
)
ceqfpUtilOutputNonPriorityPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilOutputNonPriorityPktRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilOutputNonPriorityPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    ceqfpUtilOutputNonPriorityPktRate.setDescription("This object represents the QFP output channel non-priority packet rate during this interval.")
_CeqfpUtilOutputNonPriorityBitRate_Type = CiscoQfpBitRate
_CeqfpUtilOutputNonPriorityBitRate_Object = MibTableColumn
ceqfpUtilOutputNonPriorityBitRate = _CeqfpUtilOutputNonPriorityBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 11),
    _CeqfpUtilOutputNonPriorityBitRate_Type()
)
ceqfpUtilOutputNonPriorityBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilOutputNonPriorityBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilOutputNonPriorityBitRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpUtilOutputNonPriorityBitRate.setDescription("This object represents the QFP output channel non-priority bit rate during this interval.")
_CeqfpUtilOutputTotalPktRate_Type = CiscoQfpPacketRate
_CeqfpUtilOutputTotalPktRate_Object = MibTableColumn
ceqfpUtilOutputTotalPktRate = _CeqfpUtilOutputTotalPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 12),
    _CeqfpUtilOutputTotalPktRate_Type()
)
ceqfpUtilOutputTotalPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilOutputTotalPktRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilOutputTotalPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    ceqfpUtilOutputTotalPktRate.setDescription("This object represents the QFP output channel total packet rate during this interval, which includes both priority and non-priority output packet rate.")
_CeqfpUtilOutputTotalBitRate_Type = CiscoQfpBitRate
_CeqfpUtilOutputTotalBitRate_Object = MibTableColumn
ceqfpUtilOutputTotalBitRate = _CeqfpUtilOutputTotalBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 13),
    _CeqfpUtilOutputTotalBitRate_Type()
)
ceqfpUtilOutputTotalBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilOutputTotalBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilOutputTotalBitRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpUtilOutputTotalBitRate.setDescription("This object represents the QFP output channel total bit rate during this interval, which includes both priority and non-priority bit rate.")


class _CeqfpUtilProcessingLoad_Type(Gauge32):
    """Custom type ceqfpUtilProcessingLoad based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CeqfpUtilProcessingLoad_Type.__name__ = "Gauge32"
_CeqfpUtilProcessingLoad_Object = MibTableColumn
ceqfpUtilProcessingLoad = _CeqfpUtilProcessingLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 6, 1, 14),
    _CeqfpUtilProcessingLoad_Type()
)
ceqfpUtilProcessingLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpUtilProcessingLoad.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpUtilProcessingLoad.setUnits("percent")
if mibBuilder.loadTexts:
    ceqfpUtilProcessingLoad.setDescription("This object represents the QFP processing load during this interval.")
_CeqfpMemoryResourceTable_Object = MibTable
ceqfpMemoryResourceTable = _CeqfpMemoryResourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7)
)
if mibBuilder.loadTexts:
    ceqfpMemoryResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResourceTable.setDescription("This table maintains the memory resources statistics for each QFP physical entity. An agent creates a conceptual row to this table corresponding to a QFP physical entity and its supported memory resource type upon detection of a physical entity supporting the memory resource statistics for a memory resource type. An agent destroys a conceptual row from this table corresponding to a QFP physical entity and its supported memory resource type upon removal of the QFP host physical entity or it does not receive memory resource statistics update for a certain time period. The time period to wait before deleting an entry from this table would be the discretion of the supporting device.")
_CeqfpMemoryResourceEntry_Object = MibTableRow
ceqfpMemoryResourceEntry = _CeqfpMemoryResourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1)
)
ceqfpMemoryResourceEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResType"),
)
if mibBuilder.loadTexts:
    ceqfpMemoryResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResourceEntry.setDescription("A conceptual row in the ceqfpMemoryResourceTable. There is an entry in this table for each QFP entity by a value of entPhysicalIndex and the supported memory resource type by a value of ceqfpMemoryResType.")
_CeqfpMemoryResType_Type = CiscoQfpMemoryResource
_CeqfpMemoryResType_Object = MibTableColumn
ceqfpMemoryResType = _CeqfpMemoryResType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 1),
    _CeqfpMemoryResType_Type()
)
ceqfpMemoryResType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceqfpMemoryResType.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResType.setDescription("This object indicates the type of the memory resource used by the QFP. This object is one of the indices to uniquely identify the QFP memory resource type.")
_CeqfpMemoryResTotal_Type = Gauge32
_CeqfpMemoryResTotal_Object = MibTableColumn
ceqfpMemoryResTotal = _CeqfpMemoryResTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 2),
    _CeqfpMemoryResTotal_Type()
)
ceqfpMemoryResTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResTotal.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResTotal.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResTotal.setDescription("This object represents total memory available on this memory resource.")
_CeqfpMemoryResInUse_Type = Gauge32
_CeqfpMemoryResInUse_Object = MibTableColumn
ceqfpMemoryResInUse = _CeqfpMemoryResInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 3),
    _CeqfpMemoryResInUse_Type()
)
ceqfpMemoryResInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResInUse.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResInUse.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResInUse.setDescription("This object represents the memory which is currently under use on this memory resource.")
_CeqfpMemoryResFree_Type = Gauge32
_CeqfpMemoryResFree_Object = MibTableColumn
ceqfpMemoryResFree = _CeqfpMemoryResFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 4),
    _CeqfpMemoryResFree_Type()
)
ceqfpMemoryResFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResFree.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResFree.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResFree.setDescription("This object represents the memory which is currently free on this memory resource.")
_CeqfpMemoryResLowFreeWatermark_Type = Gauge32
_CeqfpMemoryResLowFreeWatermark_Object = MibTableColumn
ceqfpMemoryResLowFreeWatermark = _CeqfpMemoryResLowFreeWatermark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 5),
    _CeqfpMemoryResLowFreeWatermark_Type()
)
ceqfpMemoryResLowFreeWatermark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResLowFreeWatermark.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResLowFreeWatermark.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResLowFreeWatermark.setDescription("This object represents lowest free water mark on this memory resource.")


class _CeqfpMemoryResRisingThreshold_Type(Unsigned32):
    """Custom type ceqfpMemoryResRisingThreshold based on Unsigned32"""
    defaultValue = 90

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CeqfpMemoryResRisingThreshold_Type.__name__ = "Unsigned32"
_CeqfpMemoryResRisingThreshold_Object = MibTableColumn
ceqfpMemoryResRisingThreshold = _CeqfpMemoryResRisingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 6),
    _CeqfpMemoryResRisingThreshold_Type()
)
ceqfpMemoryResRisingThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceqfpMemoryResRisingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResRisingThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    ceqfpMemoryResRisingThreshold.setDescription("This object represents the rising threshold value for this memory resource. A value of zero means that the rising threshold is not supported for this memory resource. The value of this object can not be set to lower than or equal to ceqfpMemoryResFallingThreshold. A rising (ceqfpMemoryResRisingThreshNotif) notification will be generated, whenever the memory resource usage (ceqfpMemoryHCResInUse) is equal to or greater than this value. After a rising notification is generated, another such notification will not be generated until the ceqfpMemoryResInUse falls below this value and reaches the ceqfpMemoryResFallingThreshold.")


class _CeqfpMemoryResFallingThreshold_Type(Unsigned32):
    """Custom type ceqfpMemoryResFallingThreshold based on Unsigned32"""
    defaultValue = 85

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CeqfpMemoryResFallingThreshold_Type.__name__ = "Unsigned32"
_CeqfpMemoryResFallingThreshold_Object = MibTableColumn
ceqfpMemoryResFallingThreshold = _CeqfpMemoryResFallingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 7),
    _CeqfpMemoryResFallingThreshold_Type()
)
ceqfpMemoryResFallingThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceqfpMemoryResFallingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResFallingThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    ceqfpMemoryResFallingThreshold.setDescription("This object represents the falling threshold value for this memory resource. A value of zero means that the falling threshold is not supported for this memory resource. The value of this object can not be set to higher than or equal to ceqfpMemoryResRisingThreshold. A falling (ceqfpMemoryResRisingThreshNotif) notification will be generated, whenever the memory resource usage (ceqfpMemoryHCResInUse) is equal to or lesser than this value. After a falling notification is generated, another such notification will not be generated until the ceqfpMemoryResInUse rises above this value and reaches the ceqfpMemoryResRisingThreshold.")
_CeqfpMemoryResTotalOvrflw_Type = Gauge32
_CeqfpMemoryResTotalOvrflw_Object = MibTableColumn
ceqfpMemoryResTotalOvrflw = _CeqfpMemoryResTotalOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 8),
    _CeqfpMemoryResTotalOvrflw_Type()
)
ceqfpMemoryResTotalOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResTotalOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResTotalOvrflw.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResTotalOvrflw.setDescription("This object represents the upper 32-bit of ceqfpMemoryResTotal. This object needs to be supported only when the value of ceqfpMemoryResTotal exceeds 32-bit, otherwise this object value would be set to 0.")
_CeqfpMemoryHCResTotal_Type = CounterBasedGauge64
_CeqfpMemoryHCResTotal_Object = MibTableColumn
ceqfpMemoryHCResTotal = _CeqfpMemoryHCResTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 9),
    _CeqfpMemoryHCResTotal_Type()
)
ceqfpMemoryHCResTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResTotal.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResTotal.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResTotal.setDescription("This object is a 64-bit version of ceqfpMemoryResTotal.")
_CeqfpMemoryResInUseOvrflw_Type = Gauge32
_CeqfpMemoryResInUseOvrflw_Object = MibTableColumn
ceqfpMemoryResInUseOvrflw = _CeqfpMemoryResInUseOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 10),
    _CeqfpMemoryResInUseOvrflw_Type()
)
ceqfpMemoryResInUseOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResInUseOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResInUseOvrflw.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResInUseOvrflw.setDescription("This object represents the upper 32-bit of ceqfpMemoryResInUse. This object needs to be supported only when the value of ceqfpMemoryResInUse exceeds 32-bit, otherwise this object value would be set to 0.")
_CeqfpMemoryHCResInUse_Type = CounterBasedGauge64
_CeqfpMemoryHCResInUse_Object = MibTableColumn
ceqfpMemoryHCResInUse = _CeqfpMemoryHCResInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 11),
    _CeqfpMemoryHCResInUse_Type()
)
ceqfpMemoryHCResInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResInUse.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResInUse.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResInUse.setDescription("This object is a 64-bit version of ceqfpMemoryInRes.")
_CeqfpMemoryResFreeOvrflw_Type = Gauge32
_CeqfpMemoryResFreeOvrflw_Object = MibTableColumn
ceqfpMemoryResFreeOvrflw = _CeqfpMemoryResFreeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 12),
    _CeqfpMemoryResFreeOvrflw_Type()
)
ceqfpMemoryResFreeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResFreeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResFreeOvrflw.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResFreeOvrflw.setDescription("This object represents the upper 32-bit of ceqfpMemoryResFree. This object needs to be supported only when the value of ceqfpMemoryResFree exceeds 32-bit, otherwise this object value would be set to 0.")
_CeqfpMemoryHCResFree_Type = CounterBasedGauge64
_CeqfpMemoryHCResFree_Object = MibTableColumn
ceqfpMemoryHCResFree = _CeqfpMemoryHCResFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 13),
    _CeqfpMemoryHCResFree_Type()
)
ceqfpMemoryHCResFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResFree.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResFree.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResFree.setDescription("This object is a 64-bit version of ceqfpMemoryResFree.")
_CeqfpMemoryResLowFreeWatermarkOvrflw_Type = Gauge32
_CeqfpMemoryResLowFreeWatermarkOvrflw_Object = MibTableColumn
ceqfpMemoryResLowFreeWatermarkOvrflw = _CeqfpMemoryResLowFreeWatermarkOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 14),
    _CeqfpMemoryResLowFreeWatermarkOvrflw_Type()
)
ceqfpMemoryResLowFreeWatermarkOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryResLowFreeWatermarkOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResLowFreeWatermarkOvrflw.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryResLowFreeWatermarkOvrflw.setDescription("This object represents the upper 32-bit of ceqfpMemoryResLowFreeWatermark. This object needs to be supported only when the value of ceqfpMemoryResLowFreeWatermark exceeds 32-bit, otherwise this object value would be set to 0.")
_CeqfpMemoryHCResLowFreeWatermark_Type = CounterBasedGauge64
_CeqfpMemoryHCResLowFreeWatermark_Object = MibTableColumn
ceqfpMemoryHCResLowFreeWatermark = _CeqfpMemoryHCResLowFreeWatermark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 7, 1, 15),
    _CeqfpMemoryHCResLowFreeWatermark_Type()
)
ceqfpMemoryHCResLowFreeWatermark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResLowFreeWatermark.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResLowFreeWatermark.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    ceqfpMemoryHCResLowFreeWatermark.setDescription("This object is a 64-bit version of ceqfpMemoryResLowFreeWatermark.")
_CeqfpThroughputTable_Object = MibTable
ceqfpThroughputTable = _CeqfpThroughputTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8)
)
if mibBuilder.loadTexts:
    ceqfpThroughputTable.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputTable.setDescription("This table maintains the throughput information for each QFP physical entity. An agent creates a conceptual row to this table corresponding to a QFP physical entity upon detection of a physical entity supporting the QFP throughput information. An agent destroys a conceptual row from this table corresponding to a QFP physical entity upon removal of the QFP host physical entity.")
_CeqfpThroughputEntry_Object = MibTableRow
ceqfpThroughputEntry = _CeqfpThroughputEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8, 1)
)
ceqfpThroughputEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceqfpThroughputEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputEntry.setDescription("A conceptual row in the ceqfpThroughputTable. There is an entry in this table for each QFP entity, as defined by a value of entPhysicalIndex.")
_CeqfpThroughputLicensedBW_Type = Counter64
_CeqfpThroughputLicensedBW_Object = MibTableColumn
ceqfpThroughputLicensedBW = _CeqfpThroughputLicensedBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8, 1, 1),
    _CeqfpThroughputLicensedBW_Type()
)
ceqfpThroughputLicensedBW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpThroughputLicensedBW.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputLicensedBW.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpThroughputLicensedBW.setDescription("This object represents the bandwidth for installed throughput license.")


class _CeqfpThroughputLevel_Type(Integer32):
    """Custom type ceqfpThroughputLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("warning", 2),
          ("exceed", 3))
    )


_CeqfpThroughputLevel_Type.__name__ = "Integer32"
_CeqfpThroughputLevel_Object = MibTableColumn
ceqfpThroughputLevel = _CeqfpThroughputLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8, 1, 2),
    _CeqfpThroughputLevel_Type()
)
ceqfpThroughputLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpThroughputLevel.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputLevel.setDescription("This object represents the current throughput level for installed throughput license. normal (1) - Throughput usage is normal warning (2) - Throughput usage has crossed the configured threshold limit exceed (3) - Throughput usage has exceeded the total licensed bandwidth")


class _CeqfpThroughputInterval_Type(Integer32):
    """Custom type ceqfpThroughputInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 86400),
    )


_CeqfpThroughputInterval_Type.__name__ = "Integer32"
_CeqfpThroughputInterval_Object = MibTableColumn
ceqfpThroughputInterval = _CeqfpThroughputInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8, 1, 3),
    _CeqfpThroughputInterval_Type()
)
ceqfpThroughputInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceqfpThroughputInterval.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ceqfpThroughputInterval.setDescription("The object represents the configured time interval at which the ceqfpThroughputLevel is checked.")


class _CeqfpThroughputThreshold_Type(Integer32):
    """Custom type ceqfpThroughputThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(75, 95),
    )


_CeqfpThroughputThreshold_Type.__name__ = "Integer32"
_CeqfpThroughputThreshold_Object = MibTableColumn
ceqfpThroughputThreshold = _CeqfpThroughputThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8, 1, 4),
    _CeqfpThroughputThreshold_Type()
)
ceqfpThroughputThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceqfpThroughputThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    ceqfpThroughputThreshold.setDescription("The object represents the configured throughput threshold.")
_CeqfpThroughputAvgRate_Type = Counter64
_CeqfpThroughputAvgRate_Object = MibTableColumn
ceqfpThroughputAvgRate = _CeqfpThroughputAvgRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 1, 8, 1, 5),
    _CeqfpThroughputAvgRate_Type()
)
ceqfpThroughputAvgRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceqfpThroughputAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputAvgRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    ceqfpThroughputAvgRate.setDescription("The object represents the average throughput rate in the interval ceqfpThroughputInterval.")
_CiscoEntityQfpNotif_ObjectIdentity = ObjectIdentity
ciscoEntityQfpNotif = _CiscoEntityQfpNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 2)
)


class _CeqfpMemoryResThreshNotifEnabled_Type(TruthValue):
    """Custom type ceqfpMemoryResThreshNotifEnabled based on TruthValue"""
    defaultValue = 2


_CeqfpMemoryResThreshNotifEnabled_Type.__name__ = "TruthValue"
_CeqfpMemoryResThreshNotifEnabled_Object = MibScalar
ceqfpMemoryResThreshNotifEnabled = _CeqfpMemoryResThreshNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 2, 1),
    _CeqfpMemoryResThreshNotifEnabled_Type()
)
ceqfpMemoryResThreshNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceqfpMemoryResThreshNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResThreshNotifEnabled.setDescription("This object controls memory resource rising and falling threshold notification. When this object contains a value 'true', then generation of memory resource threshold notification is enabled. If this object contains a value 'false', then generation of memory resource threshold notification is disabled.")


class _CeqfpMemoryResCurrentRisingThresh_Type(Unsigned32):
    """Custom type ceqfpMemoryResCurrentRisingThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CeqfpMemoryResCurrentRisingThresh_Type.__name__ = "Unsigned32"
_CeqfpMemoryResCurrentRisingThresh_Object = MibScalar
ceqfpMemoryResCurrentRisingThresh = _CeqfpMemoryResCurrentRisingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 2, 2),
    _CeqfpMemoryResCurrentRisingThresh_Type()
)
ceqfpMemoryResCurrentRisingThresh.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ceqfpMemoryResCurrentRisingThresh.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResCurrentRisingThresh.setUnits("percent")
if mibBuilder.loadTexts:
    ceqfpMemoryResCurrentRisingThresh.setDescription("This object represents the current rising threshold value, which triggers the rising threshold notification (ceqfpMemoryResRisingThreshNotif).")
_CeqfpMemoryResCurrentFallingThresh_Type = Unsigned32
_CeqfpMemoryResCurrentFallingThresh_Object = MibScalar
ceqfpMemoryResCurrentFallingThresh = _CeqfpMemoryResCurrentFallingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 2, 3),
    _CeqfpMemoryResCurrentFallingThresh_Type()
)
ceqfpMemoryResCurrentFallingThresh.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ceqfpMemoryResCurrentFallingThresh.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpMemoryResCurrentFallingThresh.setUnits("percent")
if mibBuilder.loadTexts:
    ceqfpMemoryResCurrentFallingThresh.setDescription("This object represents the current falling threshold value, which triggers the falling threshold notification (ceqfpMemoryResFallingThreshNotif).")


class _CeqfpThroughputNotifEnabled_Type(TruthValue):
    """Custom type ceqfpThroughputNotifEnabled based on TruthValue"""
    defaultValue = 2


_CeqfpThroughputNotifEnabled_Type.__name__ = "TruthValue"
_CeqfpThroughputNotifEnabled_Object = MibScalar
ceqfpThroughputNotifEnabled = _CeqfpThroughputNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 1, 2, 4),
    _CeqfpThroughputNotifEnabled_Type()
)
ceqfpThroughputNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceqfpThroughputNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputNotifEnabled.setDescription("This object controls throughput rate notification. When this object contains a value 'true', then generation of ceqfpThroughputNotif is enabled. If this object contains a value 'false', then generation of ceqfpThroughputNotif is disabled.")
_CiscoEntityQfpMIBConform_ObjectIdentity = ObjectIdentity
ciscoEntityQfpMIBConform = _CiscoEntityQfpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2)
)
_CiscoEntityQfpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntityQfpMIBCompliances = _CiscoEntityQfpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 1)
)
_CiscoEntityQfpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntityQfpMIBGroups = _CiscoEntityQfpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2)
)

# Managed Objects groups

ciscoEntityQfpSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 1)
)
ciscoEntityQfpSystemGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpSystemTrafficDirection"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpSystemState"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpNumberSystemLoads"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpSystemLastLoadTime"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpSystemGroup.setDescription("This group contains collection of QFP system information.")

ciscoEntityQfpUtilizationAlgoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 2)
)
ciscoEntityQfpUtilizationAlgoGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpFiveSecondUtilAlgo"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpOneMinuteUtilAlgo"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpFiveMinutesUtilAlgo"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpSixtyMinutesUtilAlgo"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpUtilizationAlgoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpUtilizationAlgoGroup.setDescription("This group contains collection of QFP utilization algorithm objects.")

ciscoEntityQfpUtilizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 3)
)
ciscoEntityQfpUtilizationGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpUtilInputPriorityPktRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilInputPriorityBitRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilInputNonPriorityPktRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilInputNonPriorityBitRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilInputTotalPktRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilInputTotalBitRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilOutputPriorityPktRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilOutputPriorityBitRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilOutputNonPriorityPktRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilOutputNonPriorityBitRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilOutputTotalPktRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilOutputTotalBitRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpUtilProcessingLoad"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpUtilizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpUtilizationGroup.setDescription("This group contains collection of QFP utilization information.")

ciscoEntityQfpMemoryResourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 4)
)
ciscoEntityQfpMemoryResourceGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResTotal"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResInUse"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResFree"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResLowFreeWatermark"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResRisingThreshold"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResFallingThreshold"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryResourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryResourceGroup.setDescription("This group contains collection of QFP memory resource information.")

ciscoEntityQfpMemoryResNotifGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 6)
)
ciscoEntityQfpMemoryResNotifGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResThreshNotifEnabled"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResCurrentRisingThresh"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResCurrentFallingThresh"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryResNotifGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryResNotifGroup.setDescription("This group contains memory resource notification control objects.")

ciscoEntityQfpMemoryResourceOvrflwGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 7)
)
ciscoEntityQfpMemoryResourceOvrflwGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResTotalOvrflw"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResInUseOvrflw"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResFreeOvrflw"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResLowFreeWatermarkOvrflw"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryResourceOvrflwGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryResourceOvrflwGroup.setDescription("This group contains collection of upper 32-bit QFP memory resource information.")

ciscoEntityQfpMemoryHCResourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 8)
)
ciscoEntityQfpMemoryHCResourceGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryHCResTotal"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryHCResInUse"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryHCResFree"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryHCResLowFreeWatermark"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryHCResourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityQfpMemoryHCResourceGroup.setDescription("This group contains collection of high capacity(HC) objects of QFP memory resource information.")

ceqfpThroughputGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 9)
)
ceqfpThroughputGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputLicensedBW"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputLevel"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputInterval"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputThreshold"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputAvgRate"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputNotifEnabled"))
)
if mibBuilder.loadTexts:
    ceqfpThroughputGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceqfpThroughputGroup.setDescription("This group contains collection of throughput rate information.")


# Notification objects

ceqfpMemoryResRisingThreshNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 0, 1)
)
ceqfpMemoryResRisingThreshNotif.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResInUse"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResCurrentRisingThresh"))
)
if mibBuilder.loadTexts:
    ceqfpMemoryResRisingThreshNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceqfpMemoryResRisingThreshNotif.setDescription("A notification indicating that the QFP memory usage is rising the threshold on this memory resource. This notification will be sent, whenever the QFP memory usage (ceqfpMemoryResInUse) is equal to or above the rising threshold (ceqfpMemoryResRisingThreshold). An agent may throttle the generation of consecutive ceqfpMemoryResRisingThreshNotif notification so that there is at least a five second (suggested default) gap between notification of this type.")

ceqfpMemoryResFallingThreshNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 0, 2)
)
ceqfpMemoryResFallingThreshNotif.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResInUse"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResCurrentFallingThresh"))
)
if mibBuilder.loadTexts:
    ceqfpMemoryResFallingThreshNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceqfpMemoryResFallingThreshNotif.setDescription("A notification indicating that the QFP memory usage is equal to or below the falling threshold on this memory resource. This notification will be sent, whenever the QFP memory usage (ceqfpMemoryResInUse) is equal to or below the falling threshold (ceqfpMemoryResFallingThreshold). An agent may throttle the generation of consecutive ceqfpMemoryResFallingThreshNotif notification so that there is at least a five second (suggested default) gap between notification of this type.")

ceqfpThroughputNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 0, 3)
)
ceqfpThroughputNotif.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputLicensedBW"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputLevel"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputAvgRate"))
)
if mibBuilder.loadTexts:
    ceqfpThroughputNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceqfpThroughputNotif.setDescription("A notification indicating that the average throughput rate for the configured interval has exceeded the threshold or reached maximum bandwidth allowed. This notification will be sent, whenever the ceqfpThroughputLevel object has the value warning(2) or exceed(3). The condition for trap generation will be checked in every ceqfpThroughputInterval. ceqfpThroughputNotif with ceqfpThrougputLevel as warning(2) indicates that average throughput rate has crossed the configured threshold. ceqfpThroughputNotif with ceqfpThrougputLevel as exceed(3) indicates that average throughput rate has reached maximum licensed bandwidth.")


# Notifications groups

ciscoEntityQfpNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 2, 5)
)
ciscoEntityQfpNotifGroup.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResRisingThreshNotif"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpMemoryResFallingThreshNotif"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputNotif"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntityQfpNotifGroup.setDescription("This group contains collection of QFP notifications.")


# Agent capabilities


# Module compliance

ciscoEntityQfpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 1, 1)
)
ciscoEntityQfpMIBComplianceRev1.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpSystemGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpUtilizationGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpUtilizationAlgoGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpMemoryResourceGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpMemoryResNotifGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityQfpMIBComplianceRev1.setDescription("The compliance statement for CISCO-ENTITY-QFP-MIB")

ciscoEntityQfpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 715, 2, 1, 2)
)
ciscoEntityQfpMIBComplianceRev2.setObjects(
      *(("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpSystemGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpUtilizationGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpUtilizationAlgoGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpMemoryResourceGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpMemoryResourceOvrflwGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpMemoryHCResourceGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpMemoryResNotifGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ciscoEntityQfpNotifGroup"),
        ("CISCO-ENTITY-QFP-MIB", "ceqfpThroughputGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityQfpMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntityQfpMIBComplianceRev2.setDescription("The compliance statement for CISCO-ENTITY-QFP-MIB. This compliance module deprecates ciscoEntityQfpMIBComplianceRev1.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-QFP-MIB",
    **{"CiscoQfpPacketRate": CiscoQfpPacketRate,
       "CiscoQfpBitRate": CiscoQfpBitRate,
       "CiscoQfpTimeInterval": CiscoQfpTimeInterval,
       "CiscoQfpMemoryResource": CiscoQfpMemoryResource,
       "ciscoEntityQfpMIB": ciscoEntityQfpMIB,
       "ciscoEntityQfpMIBNotifs": ciscoEntityQfpMIBNotifs,
       "ceqfpMemoryResRisingThreshNotif": ceqfpMemoryResRisingThreshNotif,
       "ceqfpMemoryResFallingThreshNotif": ceqfpMemoryResFallingThreshNotif,
       "ceqfpThroughputNotif": ceqfpThroughputNotif,
       "ciscoEntityQfpMIBObjects": ciscoEntityQfpMIBObjects,
       "ciscoEntityQfp": ciscoEntityQfp,
       "ceqfpSystemTable": ceqfpSystemTable,
       "ceqfpSystemEntry": ceqfpSystemEntry,
       "ceqfpSystemTrafficDirection": ceqfpSystemTrafficDirection,
       "ceqfpSystemState": ceqfpSystemState,
       "ceqfpNumberSystemLoads": ceqfpNumberSystemLoads,
       "ceqfpSystemLastLoadTime": ceqfpSystemLastLoadTime,
       "ceqfpFiveSecondUtilAlgo": ceqfpFiveSecondUtilAlgo,
       "ceqfpOneMinuteUtilAlgo": ceqfpOneMinuteUtilAlgo,
       "ceqfpFiveMinutesUtilAlgo": ceqfpFiveMinutesUtilAlgo,
       "ceqfpSixtyMinutesUtilAlgo": ceqfpSixtyMinutesUtilAlgo,
       "ceqfpUtilizationTable": ceqfpUtilizationTable,
       "ceqfpUtilizationEntry": ceqfpUtilizationEntry,
       "ceqfpUtilTimeInterval": ceqfpUtilTimeInterval,
       "ceqfpUtilInputPriorityPktRate": ceqfpUtilInputPriorityPktRate,
       "ceqfpUtilInputPriorityBitRate": ceqfpUtilInputPriorityBitRate,
       "ceqfpUtilInputNonPriorityPktRate": ceqfpUtilInputNonPriorityPktRate,
       "ceqfpUtilInputNonPriorityBitRate": ceqfpUtilInputNonPriorityBitRate,
       "ceqfpUtilInputTotalPktRate": ceqfpUtilInputTotalPktRate,
       "ceqfpUtilInputTotalBitRate": ceqfpUtilInputTotalBitRate,
       "ceqfpUtilOutputPriorityPktRate": ceqfpUtilOutputPriorityPktRate,
       "ceqfpUtilOutputPriorityBitRate": ceqfpUtilOutputPriorityBitRate,
       "ceqfpUtilOutputNonPriorityPktRate": ceqfpUtilOutputNonPriorityPktRate,
       "ceqfpUtilOutputNonPriorityBitRate": ceqfpUtilOutputNonPriorityBitRate,
       "ceqfpUtilOutputTotalPktRate": ceqfpUtilOutputTotalPktRate,
       "ceqfpUtilOutputTotalBitRate": ceqfpUtilOutputTotalBitRate,
       "ceqfpUtilProcessingLoad": ceqfpUtilProcessingLoad,
       "ceqfpMemoryResourceTable": ceqfpMemoryResourceTable,
       "ceqfpMemoryResourceEntry": ceqfpMemoryResourceEntry,
       "ceqfpMemoryResType": ceqfpMemoryResType,
       "ceqfpMemoryResTotal": ceqfpMemoryResTotal,
       "ceqfpMemoryResInUse": ceqfpMemoryResInUse,
       "ceqfpMemoryResFree": ceqfpMemoryResFree,
       "ceqfpMemoryResLowFreeWatermark": ceqfpMemoryResLowFreeWatermark,
       "ceqfpMemoryResRisingThreshold": ceqfpMemoryResRisingThreshold,
       "ceqfpMemoryResFallingThreshold": ceqfpMemoryResFallingThreshold,
       "ceqfpMemoryResTotalOvrflw": ceqfpMemoryResTotalOvrflw,
       "ceqfpMemoryHCResTotal": ceqfpMemoryHCResTotal,
       "ceqfpMemoryResInUseOvrflw": ceqfpMemoryResInUseOvrflw,
       "ceqfpMemoryHCResInUse": ceqfpMemoryHCResInUse,
       "ceqfpMemoryResFreeOvrflw": ceqfpMemoryResFreeOvrflw,
       "ceqfpMemoryHCResFree": ceqfpMemoryHCResFree,
       "ceqfpMemoryResLowFreeWatermarkOvrflw": ceqfpMemoryResLowFreeWatermarkOvrflw,
       "ceqfpMemoryHCResLowFreeWatermark": ceqfpMemoryHCResLowFreeWatermark,
       "ceqfpThroughputTable": ceqfpThroughputTable,
       "ceqfpThroughputEntry": ceqfpThroughputEntry,
       "ceqfpThroughputLicensedBW": ceqfpThroughputLicensedBW,
       "ceqfpThroughputLevel": ceqfpThroughputLevel,
       "ceqfpThroughputInterval": ceqfpThroughputInterval,
       "ceqfpThroughputThreshold": ceqfpThroughputThreshold,
       "ceqfpThroughputAvgRate": ceqfpThroughputAvgRate,
       "ciscoEntityQfpNotif": ciscoEntityQfpNotif,
       "ceqfpMemoryResThreshNotifEnabled": ceqfpMemoryResThreshNotifEnabled,
       "ceqfpMemoryResCurrentRisingThresh": ceqfpMemoryResCurrentRisingThresh,
       "ceqfpMemoryResCurrentFallingThresh": ceqfpMemoryResCurrentFallingThresh,
       "ceqfpThroughputNotifEnabled": ceqfpThroughputNotifEnabled,
       "ciscoEntityQfpMIBConform": ciscoEntityQfpMIBConform,
       "ciscoEntityQfpMIBCompliances": ciscoEntityQfpMIBCompliances,
       "ciscoEntityQfpMIBComplianceRev1": ciscoEntityQfpMIBComplianceRev1,
       "ciscoEntityQfpMIBComplianceRev2": ciscoEntityQfpMIBComplianceRev2,
       "ciscoEntityQfpMIBGroups": ciscoEntityQfpMIBGroups,
       "ciscoEntityQfpSystemGroup": ciscoEntityQfpSystemGroup,
       "ciscoEntityQfpUtilizationAlgoGroup": ciscoEntityQfpUtilizationAlgoGroup,
       "ciscoEntityQfpUtilizationGroup": ciscoEntityQfpUtilizationGroup,
       "ciscoEntityQfpMemoryResourceGroup": ciscoEntityQfpMemoryResourceGroup,
       "ciscoEntityQfpNotifGroup": ciscoEntityQfpNotifGroup,
       "ciscoEntityQfpMemoryResNotifGroup": ciscoEntityQfpMemoryResNotifGroup,
       "ciscoEntityQfpMemoryResourceOvrflwGroup": ciscoEntityQfpMemoryResourceOvrflwGroup,
       "ciscoEntityQfpMemoryHCResourceGroup": ciscoEntityQfpMemoryHCResourceGroup,
       "ceqfpThroughputGroup": ceqfpThroughputGroup}
)
