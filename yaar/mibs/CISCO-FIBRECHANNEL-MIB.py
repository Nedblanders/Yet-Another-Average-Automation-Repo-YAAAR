# SNMP MIB module (CISCO-FIBRECHANNEL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIBRECHANNEL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:18:51 2026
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

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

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

ciscoFibreChanMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053)
)
if mibBuilder.loadTexts:
    ciscoFibreChanMIB.setLastUpdated("202105070000Z")
if mibBuilder.loadTexts:
    ciscoFibreChanMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFibreChanMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-<list>@cisco.com")
if mibBuilder.loadTexts:
    ciscoFibreChanMIB.setDescription("This MIB module defines the managed objects for physical layer characteristics of Fibre Channel interfaces and performance statistics objects for protocol specific counters in Fibre Channel devices. Performance monitoring (PM) parameters are used by service providers to gather, store, set thresholds for and report performance data for early detection of problems. Thresholds are used to set error levels for each PM parameter. During the accumulation cycle, if the current value of a performance monitoring parameter reaches or exceeds its corresponding threshold value, a threshold crossing alarm (TCA) is generated. The TCAs provide early detection of performance degradation.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CoiIntervalType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("fifteenMin", 1),
          ("oneDay", 2),
          ("thirtySeconds", 3))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the time period over which performance monitoring data has been collected. Valid values are - fifteenMin(1) - values for the 15 min interval. oneDay(2) - values for the 1 Day interval. thirtySeconds(3) - values for the 30 second interval"


# MIB Managed Objects in the order of their OIDs

_CiscoFibreChanMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFibreChanMIBNotifs = _CiscoFibreChanMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 0)
)
_CiscoFibreChanMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFibreChanMIBObjects = _CiscoFibreChanMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1)
)
_CoiFibreChanController_ObjectIdentity = ObjectIdentity
coiFibreChanController = _CoiFibreChanController_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1)
)
_CoiFibreChanControllerTable_Object = MibTable
coiFibreChanControllerTable = _CoiFibreChanControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1, 1)
)
if mibBuilder.loadTexts:
    coiFibreChanControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    coiFibreChanControllerTable.setDescription("This table provides management information for physical layer related attributes of interfaces with an ifType of FibreChannel(56)")
_CoiFibreChanControllerEntry_Object = MibTableRow
coiFibreChanControllerEntry = _CoiFibreChanControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1, 1, 1)
)
coiFibreChanControllerEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coiFibreChanControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFibreChanControllerEntry.setDescription("An entry containing management information on physical layer related attributes of interfaces with an ifType FibreChannel(56). Entries are created by the feature when a new interface is added. Entries are deleted by the agent when an interface is removed.")


class _CoiFibreChanControllerAdminStatus_Type(Integer32):
    """Custom type coiFibreChanControllerAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("down", 0),
          ("up", 1))
    )


_CoiFibreChanControllerAdminStatus_Type.__name__ = "Integer32"
_CoiFibreChanControllerAdminStatus_Object = MibTableColumn
coiFibreChanControllerAdminStatus = _CoiFibreChanControllerAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1, 1, 1, 1),
    _CoiFibreChanControllerAdminStatus_Type()
)
coiFibreChanControllerAdminStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFibreChanControllerAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiFibreChanControllerAdminStatus.setDescription("This object gives the administration status of the Fibre Channel interfaces. when it is set to down(0), it results in transmitted being stopped and there should be corresponding change in coiFibreChanControllerOperStatus. Valid values are : down(0): The controller is in down state. up(1): The controller is in up state")


class _CoiFibreChanControllerOperStatus_Type(Integer32):
    """Custom type coiFibreChanControllerOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("down", 0),
          ("up", 1))
    )


_CoiFibreChanControllerOperStatus_Type.__name__ = "Integer32"
_CoiFibreChanControllerOperStatus_Object = MibTableColumn
coiFibreChanControllerOperStatus = _CoiFibreChanControllerOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1, 1, 1, 2),
    _CoiFibreChanControllerOperStatus_Type()
)
coiFibreChanControllerOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFibreChanControllerOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiFibreChanControllerOperStatus.setDescription("This object gives the current operational state of the Fibre Channel controller, valid values are - down(0): The controller is in down state. up(1): The controller is in up state. If coiFibreChanControllerAdminStatus is down(0) then coiFibreChanControllerOperStatus should be down(0). If coiFibreChanControllerAdminStatus is changed to up(1) then coiFibreChanControllerOperStatus should change to up(1), provided the controller is operational and ready to transmit traffic. It should remain in down(0) if there is a fault that prevents it from going to the up(1) state. ")


class _CoiFibreChanControllerLoopbackInfo_Type(Integer32):
    """Custom type coiFibreChanControllerLoopbackInfo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loopbackNone", 0),
          ("loopbackLine", 1),
          ("loopbackInternal", 2))
    )


_CoiFibreChanControllerLoopbackInfo_Type.__name__ = "Integer32"
_CoiFibreChanControllerLoopbackInfo_Object = MibTableColumn
coiFibreChanControllerLoopbackInfo = _CoiFibreChanControllerLoopbackInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1, 1, 1, 3),
    _CoiFibreChanControllerLoopbackInfo_Type()
)
coiFibreChanControllerLoopbackInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFibreChanControllerLoopbackInfo.setStatus("current")
if mibBuilder.loadTexts:
    coiFibreChanControllerLoopbackInfo.setDescription("This object gives the loopback value of the Fibre Channel controller, valid values are - loopbackNone(0): No controller loopback info loopbackLine(1): The controller loopback info is line level loopbackInternal(2): The controller loopback info is internal level. ")


class _CoiFibreChanControllerAlarmStatus_Type(Bits):
    """Custom type coiFibreChanControllerAlarmStatus based on Bits"""
    namedValues = NamedValues(
        *(("noAlarm", 0),
          ("los", 1),
          ("syncLoss", 2),
          ("pcsErr", 3),
          ("hiBer", 4),
          ("localFault", 5),
          ("remoteFault", 6),
          ("nos", 7),
          ("squelch", 8))
    )

_CoiFibreChanControllerAlarmStatus_Type.__name__ = "Bits"
_CoiFibreChanControllerAlarmStatus_Object = MibTableColumn
coiFibreChanControllerAlarmStatus = _CoiFibreChanControllerAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 1, 1, 1, 4),
    _CoiFibreChanControllerAlarmStatus_Type()
)
coiFibreChanControllerAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFibreChanControllerAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiFibreChanControllerAlarmStatus.setDescription("This object indicates the current defect status of the Fibre Channel controller. Valid values are - noAlarm(0): No Alarm. This bit will be set when none of the following defect bits are set. los(1): LOS (Loss Of Signal). This bit will be set when LOS alarm condition is detected on the Fibre Channel Recieve side. syncLoss(2): Sync Loss alarm. pcsErr(3): PCS (Physical Coding Sublayer) Error alarm. hiBer(4): high BER(Block Errored Seconds Ratio) alarm. localFault(5): Local Fault alarm. remoteFault(6): Remote Fault alarm. nos(7): NOS (Not-Operational primitive Sequence). squelch(8): Squelch alarm.")
_CoiFcPm_ObjectIdentity = ObjectIdentity
coiFcPm = _CoiFcPm_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2)
)
_CoiFcPmCurrentTable_ObjectIdentity = ObjectIdentity
coiFcPmCurrentTable = _CoiFcPmCurrentTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1)
)
_CoiFcPmCurrentEntry_Object = MibTableRow
coiFcPmCurrentEntry = _CoiFcPmCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1)
)
coiFcPmCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiFcPmCurrentIntervalType"),
)
if mibBuilder.loadTexts:
    coiFcPmCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmCurrentEntry.setDescription("An entry containing Fibre Channel layer performance monitoring current interval data for Fibre Channel Controller.")
_CoiFcPmCurrentIntervalType_Type = CoiIntervalType
_CoiFcPmCurrentIntervalType_Object = MibTableColumn
coiFcPmCurrentIntervalType = _CoiFcPmCurrentIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 1),
    _CoiFcPmCurrentIntervalType_Type()
)
coiFcPmCurrentIntervalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmCurrentIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmCurrentIntervalType.setDescription("This object gives the interval type for which Fibre Channel layer current performance monitoring data is collected.")
_CoiFcPmIfInOctets_Type = Counter64
_CoiFcPmIfInOctets_Object = MibTableColumn
coiFcPmIfInOctets = _CoiFcPmIfInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 2),
    _CoiFcPmIfInOctets_Type()
)
coiFcPmIfInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmIfInOctets.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmIfInOctets.setDescription("This object gives the number of bytes received since the last counter reset.")
_CoiFcPmRxTotalPkts_Type = Counter64
_CoiFcPmRxTotalPkts_Object = MibTableColumn
coiFcPmRxTotalPkts = _CoiFcPmRxTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 3),
    _CoiFcPmRxTotalPkts_Type()
)
coiFcPmRxTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmRxTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmRxTotalPkts.setDescription("This object gives the number of receive packets.")
_CoiFcPmIfInErrors_Type = Counter64
_CoiFcPmIfInErrors_Object = MibTableColumn
coiFcPmIfInErrors = _CoiFcPmIfInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 4),
    _CoiFcPmIfInErrors_Type()
)
coiFcPmIfInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmIfInErrors.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmIfInErrors.setDescription("This object gives the number of receive errors.")
_CoiFcPmRxBadFcs_Type = Counter64
_CoiFcPmRxBadFcs_Object = MibTableColumn
coiFcPmRxBadFcs = _CoiFcPmRxBadFcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 5),
    _CoiFcPmRxBadFcs_Type()
)
coiFcPmRxBadFcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmRxBadFcs.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmRxBadFcs.setDescription("This object gives the number of received frames with bad FCS, no coding error.")
_CoiFcPmRxFramesTooShort_Type = Counter64
_CoiFcPmRxFramesTooShort_Object = MibTableColumn
coiFcPmRxFramesTooShort = _CoiFcPmRxFramesTooShort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 6),
    _CoiFcPmRxFramesTooShort_Type()
)
coiFcPmRxFramesTooShort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmRxFramesTooShort.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmRxFramesTooShort.setDescription("This object gives the number of truncated received frames.")
_CoiFcPmRxFramesTooLong_Type = Counter64
_CoiFcPmRxFramesTooLong_Object = MibTableColumn
coiFcPmRxFramesTooLong = _CoiFcPmRxFramesTooLong_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 7),
    _CoiFcPmRxFramesTooLong_Type()
)
coiFcPmRxFramesTooLong.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmRxFramesTooLong.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmRxFramesTooLong.setDescription("This object gives the number of too long received frames.")
_CoiFcPmIfOutOctets_Type = Counter64
_CoiFcPmIfOutOctets_Object = MibTableColumn
coiFcPmIfOutOctets = _CoiFcPmIfOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 8),
    _CoiFcPmIfOutOctets_Type()
)
coiFcPmIfOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmIfOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmIfOutOctets.setDescription("This object gives the number of octets transmitted out of the interface, including framing characters.")
_CoiFcPmTxTotalPkts_Type = Counter64
_CoiFcPmTxTotalPkts_Object = MibTableColumn
coiFcPmTxTotalPkts = _CoiFcPmTxTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 9),
    _CoiFcPmTxTotalPkts_Type()
)
coiFcPmTxTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmTxTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmTxTotalPkts.setDescription("This object gives the number of transmitted packets.")
_CoiFcPmTxBadFcs_Type = Counter64
_CoiFcPmTxBadFcs_Object = MibTableColumn
coiFcPmTxBadFcs = _CoiFcPmTxBadFcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 10),
    _CoiFcPmTxBadFcs_Type()
)
coiFcPmTxBadFcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmTxBadFcs.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmTxBadFcs.setDescription("This object gives the number of transmitted frames with bad FCS, no coding error.")
_CoiFcPmTxFramesTooShort_Type = Counter64
_CoiFcPmTxFramesTooShort_Object = MibTableColumn
coiFcPmTxFramesTooShort = _CoiFcPmTxFramesTooShort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 11),
    _CoiFcPmTxFramesTooShort_Type()
)
coiFcPmTxFramesTooShort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmTxFramesTooShort.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmTxFramesTooShort.setDescription("This object gives the number of truncated transmitted frames.")
_CoiFcPmTxFramesTooLong_Type = Counter64
_CoiFcPmTxFramesTooLong_Object = MibTableColumn
coiFcPmTxFramesTooLong = _CoiFcPmTxFramesTooLong_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 12),
    _CoiFcPmTxFramesTooLong_Type()
)
coiFcPmTxFramesTooLong.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmTxFramesTooLong.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmTxFramesTooLong.setDescription("This object gives the number of too long transmitted frames.")
_CoiFcCurrentPmValidData_Type = TruthValue
_CoiFcCurrentPmValidData_Object = MibTableColumn
coiFcCurrentPmValidData = _CoiFcCurrentPmValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 1, 1, 13),
    _CoiFcCurrentPmValidData_Type()
)
coiFcCurrentPmValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcCurrentPmValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiFcCurrentPmValidData.setDescription("This variable indicates if the Fibre Channel layer performance monitoring data for the interval identified by coiFcPmCurrentIntervalType is valid.")
_CoiFcPmHistoryTable_ObjectIdentity = ObjectIdentity
coiFcPmHistoryTable = _CoiFcPmHistoryTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2)
)
_CoiFcPmHistoryEntry_Object = MibTableRow
coiFcPmHistoryEntry = _CoiFcPmHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1)
)
coiFcPmHistoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiFcPmHistoryIntervalType"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiFcPmIntervalNumber"),
)
if mibBuilder.loadTexts:
    coiFcPmHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryEntry.setDescription("An entry containing Fibre Channel layer performance monitoring historical interval data for Fibre Channel Controller.")
_CoiFcPmHistoryIntervalType_Type = CoiIntervalType
_CoiFcPmHistoryIntervalType_Object = MibTableColumn
coiFcPmHistoryIntervalType = _CoiFcPmHistoryIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 1),
    _CoiFcPmHistoryIntervalType_Type()
)
coiFcPmHistoryIntervalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryIntervalType.setDescription("This object gives the interval type for which Fibre Channel layer historical performance monitoring data is collected.")


class _CoiFcPmIntervalNumber_Type(Unsigned32):
    """Custom type coiFcPmIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CoiFcPmIntervalNumber_Type.__name__ = "Unsigned32"
_CoiFcPmIntervalNumber_Object = MibTableColumn
coiFcPmIntervalNumber = _CoiFcPmIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 2),
    _CoiFcPmIntervalNumber_Type()
)
coiFcPmIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFcPmIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmIntervalNumber.setDescription("This object gives the interval number for Fibre Channel layer performance monitoring data in given interval.")
_CoiFcPmHistoryIfInOctets_Type = Counter64
_CoiFcPmHistoryIfInOctets_Object = MibTableColumn
coiFcPmHistoryIfInOctets = _CoiFcPmHistoryIfInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 3),
    _CoiFcPmHistoryIfInOctets_Type()
)
coiFcPmHistoryIfInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryIfInOctets.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryIfInOctets.setDescription("This object gives the number of bytes received since the last counter reset.")
_CoiFcPmHistoryRxTotalPkts_Type = Counter64
_CoiFcPmHistoryRxTotalPkts_Object = MibTableColumn
coiFcPmHistoryRxTotalPkts = _CoiFcPmHistoryRxTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 4),
    _CoiFcPmHistoryRxTotalPkts_Type()
)
coiFcPmHistoryRxTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxTotalPkts.setDescription("This object gives the number of receive packets.")
_CoiFcPmHistoryIfInErrors_Type = Counter64
_CoiFcPmHistoryIfInErrors_Object = MibTableColumn
coiFcPmHistoryIfInErrors = _CoiFcPmHistoryIfInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 5),
    _CoiFcPmHistoryIfInErrors_Type()
)
coiFcPmHistoryIfInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryIfInErrors.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryIfInErrors.setDescription("This object gives the number of receive errors.")
_CoiFcPmHistoryRxBadFcs_Type = Counter64
_CoiFcPmHistoryRxBadFcs_Object = MibTableColumn
coiFcPmHistoryRxBadFcs = _CoiFcPmHistoryRxBadFcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 6),
    _CoiFcPmHistoryRxBadFcs_Type()
)
coiFcPmHistoryRxBadFcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxBadFcs.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxBadFcs.setDescription("This object gives the number of received frames with bad FCS, no coding error.")
_CoiFcPmHistoryRxFramesTooShort_Type = Counter64
_CoiFcPmHistoryRxFramesTooShort_Object = MibTableColumn
coiFcPmHistoryRxFramesTooShort = _CoiFcPmHistoryRxFramesTooShort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 7),
    _CoiFcPmHistoryRxFramesTooShort_Type()
)
coiFcPmHistoryRxFramesTooShort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxFramesTooShort.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxFramesTooShort.setDescription("This object gives the number of truncated received frames.")
_CoiFcPmHistoryRxFramesTooLong_Type = Counter64
_CoiFcPmHistoryRxFramesTooLong_Object = MibTableColumn
coiFcPmHistoryRxFramesTooLong = _CoiFcPmHistoryRxFramesTooLong_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 8),
    _CoiFcPmHistoryRxFramesTooLong_Type()
)
coiFcPmHistoryRxFramesTooLong.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxFramesTooLong.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryRxFramesTooLong.setDescription("This object gives the number of too long received frames.")
_CoiFcPmHistoryIfOutOctets_Type = Counter64
_CoiFcPmHistoryIfOutOctets_Object = MibTableColumn
coiFcPmHistoryIfOutOctets = _CoiFcPmHistoryIfOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 9),
    _CoiFcPmHistoryIfOutOctets_Type()
)
coiFcPmHistoryIfOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryIfOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryIfOutOctets.setDescription("This object gives the number of octets transmitted out of the interface, including framing characters.")
_CoiFcPmHistoryTxTotalPkts_Type = Counter64
_CoiFcPmHistoryTxTotalPkts_Object = MibTableColumn
coiFcPmHistoryTxTotalPkts = _CoiFcPmHistoryTxTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 10),
    _CoiFcPmHistoryTxTotalPkts_Type()
)
coiFcPmHistoryTxTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxTotalPkts.setDescription("This object gives the number of transmitted packets.")
_CoiFcPmHistoryTxBadFcs_Type = Counter64
_CoiFcPmHistoryTxBadFcs_Object = MibTableColumn
coiFcPmHistoryTxBadFcs = _CoiFcPmHistoryTxBadFcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 11),
    _CoiFcPmHistoryTxBadFcs_Type()
)
coiFcPmHistoryTxBadFcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxBadFcs.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxBadFcs.setDescription("This object gives the number of transmitted frames with bad FCS, no coding error.")
_CoiFcPmHistoryTxFramesTooShort_Type = Counter64
_CoiFcPmHistoryTxFramesTooShort_Object = MibTableColumn
coiFcPmHistoryTxFramesTooShort = _CoiFcPmHistoryTxFramesTooShort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 12),
    _CoiFcPmHistoryTxFramesTooShort_Type()
)
coiFcPmHistoryTxFramesTooShort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxFramesTooShort.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxFramesTooShort.setDescription("This object gives the number of truncated transmitted frames.")
_CoiFcPmHistoryTxFramesTooLong_Type = Counter64
_CoiFcPmHistoryTxFramesTooLong_Object = MibTableColumn
coiFcPmHistoryTxFramesTooLong = _CoiFcPmHistoryTxFramesTooLong_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 13),
    _CoiFcPmHistoryTxFramesTooLong_Type()
)
coiFcPmHistoryTxFramesTooLong.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxFramesTooLong.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryTxFramesTooLong.setDescription("This object gives the number of too long transmitted frames.")
_CoiFcPmHistoryValidData_Type = TruthValue
_CoiFcPmHistoryValidData_Object = MibTableColumn
coiFcPmHistoryValidData = _CoiFcPmHistoryValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 2, 2, 1, 14),
    _CoiFcPmHistoryValidData_Type()
)
coiFcPmHistoryValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFcPmHistoryValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiFcPmHistoryValidData.setDescription("This variable indicates if the Fibre Channel layer performance monitoring data for the interval identified by coiFcPmHistoryIntervalType is valid.")
_CoiFecPm_ObjectIdentity = ObjectIdentity
coiFecPm = _CoiFecPm_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3)
)
_CoiFecPmCurrentTable_ObjectIdentity = ObjectIdentity
coiFecPmCurrentTable = _CoiFecPmCurrentTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1)
)
_CoiFecPmCurrentEntry_Object = MibTableRow
coiFecPmCurrentEntry = _CoiFecPmCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1)
)
coiFecPmCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiFecPmCurrentIntervalType"),
)
if mibBuilder.loadTexts:
    coiFecPmCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmCurrentEntry.setDescription("An entry containing FEC layer performance monitoring current interval data for Fibre Channel Controller.")
_CoiFecPmCurrentIntervalType_Type = CoiIntervalType
_CoiFecPmCurrentIntervalType_Object = MibTableColumn
coiFecPmCurrentIntervalType = _CoiFecPmCurrentIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 1),
    _CoiFecPmCurrentIntervalType_Type()
)
coiFecPmCurrentIntervalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmCurrentIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmCurrentIntervalType.setDescription("This object gives the interval type for which FEC layer current performance monitoring data is collected.")
_CoiFecPmCorWordErrs_Type = Counter64
_CoiFecPmCorWordErrs_Object = MibTableColumn
coiFecPmCorWordErrs = _CoiFecPmCorWordErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 2),
    _CoiFecPmCorWordErrs_Type()
)
coiFecPmCorWordErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmCorWordErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmCorWordErrs.setDescription("This object gives the number of corrected word errors.")
_CoiFecPmUncorWords_Type = Counter64
_CoiFecPmUncorWords_Object = MibTableColumn
coiFecPmUncorWords = _CoiFecPmUncorWords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 3),
    _CoiFecPmUncorWords_Type()
)
coiFecPmUncorWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmUncorWords.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmUncorWords.setDescription("This object gives the number of number of uncorrectable words encountered.")
_CoiFecPmPreFECMin_Type = DisplayString
_CoiFecPmPreFECMin_Object = MibTableColumn
coiFecPmPreFECMin = _CoiFecPmPreFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 4),
    _CoiFecPmPreFECMin_Type()
)
coiFecPmPreFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmPreFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmPreFECMin.setDescription("This object gives the minimum value of PreFEC BER.")
_CoiFecPmPreFECMax_Type = DisplayString
_CoiFecPmPreFECMax_Object = MibTableColumn
coiFecPmPreFECMax = _CoiFecPmPreFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 5),
    _CoiFecPmPreFECMax_Type()
)
coiFecPmPreFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmPreFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmPreFECMax.setDescription("This object gives the maximum value of PreFEC BER.")
_CoiFecPmPreFECAvg_Type = DisplayString
_CoiFecPmPreFECAvg_Object = MibTableColumn
coiFecPmPreFECAvg = _CoiFecPmPreFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 6),
    _CoiFecPmPreFECAvg_Type()
)
coiFecPmPreFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmPreFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmPreFECAvg.setDescription("This object gives the average value of PreFEC BER.")
_CoiFecPmPostFECMin_Type = DisplayString
_CoiFecPmPostFECMin_Object = MibTableColumn
coiFecPmPostFECMin = _CoiFecPmPostFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 7),
    _CoiFecPmPostFECMin_Type()
)
coiFecPmPostFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmPostFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmPostFECMin.setDescription("This object gives the minimum value of PostFEC BER.")
_CoiFecPmPostFECMax_Type = DisplayString
_CoiFecPmPostFECMax_Object = MibTableColumn
coiFecPmPostFECMax = _CoiFecPmPostFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 8),
    _CoiFecPmPostFECMax_Type()
)
coiFecPmPostFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmPostFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmPostFECMax.setDescription("This object gives the maximum value of PostFEC BER.")
_CoiFecPmPostFECAvg_Type = DisplayString
_CoiFecPmPostFECAvg_Object = MibTableColumn
coiFecPmPostFECAvg = _CoiFecPmPostFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 9),
    _CoiFecPmPostFECAvg_Type()
)
coiFecPmPostFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmPostFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmPostFECAvg.setDescription("This object gives the average value of PostFEC BER.")
_CoiFecPmQFactorMin_Type = DisplayString
_CoiFecPmQFactorMin_Object = MibTableColumn
coiFecPmQFactorMin = _CoiFecPmQFactorMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 10),
    _CoiFecPmQFactorMin_Type()
)
coiFecPmQFactorMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmQFactorMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmQFactorMin.setDescription("This object gives the minimum value of Q Factor.")
_CoiFecPmQFactorMax_Type = DisplayString
_CoiFecPmQFactorMax_Object = MibTableColumn
coiFecPmQFactorMax = _CoiFecPmQFactorMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 11),
    _CoiFecPmQFactorMax_Type()
)
coiFecPmQFactorMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmQFactorMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmQFactorMax.setDescription("This object gives the maximum value of Q Factor.")
_CoiFecPmQFactorAvg_Type = DisplayString
_CoiFecPmQFactorAvg_Object = MibTableColumn
coiFecPmQFactorAvg = _CoiFecPmQFactorAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 12),
    _CoiFecPmQFactorAvg_Type()
)
coiFecPmQFactorAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmQFactorAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmQFactorAvg.setDescription("This object gives the average value of Q Factor.")
_CoiFecPmQMarginMin_Type = DisplayString
_CoiFecPmQMarginMin_Object = MibTableColumn
coiFecPmQMarginMin = _CoiFecPmQMarginMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 13),
    _CoiFecPmQMarginMin_Type()
)
coiFecPmQMarginMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmQMarginMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmQMarginMin.setDescription("This object gives the minimum value of Q Margin.")
_CoiFecPmQMarginMax_Type = DisplayString
_CoiFecPmQMarginMax_Object = MibTableColumn
coiFecPmQMarginMax = _CoiFecPmQMarginMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 14),
    _CoiFecPmQMarginMax_Type()
)
coiFecPmQMarginMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmQMarginMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmQMarginMax.setDescription("This object gives the maximum value of Q Margin.")
_CoiFecPmQMarginAvg_Type = DisplayString
_CoiFecPmQMarginAvg_Object = MibTableColumn
coiFecPmQMarginAvg = _CoiFecPmQMarginAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 15),
    _CoiFecPmQMarginAvg_Type()
)
coiFecPmQMarginAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmQMarginAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmQMarginAvg.setDescription("This object gives the average value of Q Margin.")
_CoiFecPmInstQMarginMin_Type = DisplayString
_CoiFecPmInstQMarginMin_Object = MibTableColumn
coiFecPmInstQMarginMin = _CoiFecPmInstQMarginMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 16),
    _CoiFecPmInstQMarginMin_Type()
)
coiFecPmInstQMarginMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmInstQMarginMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmInstQMarginMin.setDescription("This object gives the minimum value of Instantaneous Q Margin.")
_CoiFecPmInstQMarginMax_Type = DisplayString
_CoiFecPmInstQMarginMax_Object = MibTableColumn
coiFecPmInstQMarginMax = _CoiFecPmInstQMarginMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 17),
    _CoiFecPmInstQMarginMax_Type()
)
coiFecPmInstQMarginMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmInstQMarginMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmInstQMarginMax.setDescription("This object gives the maximum value of Instantaneous Q Margin.")
_CoiFecPmInstQMarginAvg_Type = DisplayString
_CoiFecPmInstQMarginAvg_Object = MibTableColumn
coiFecPmInstQMarginAvg = _CoiFecPmInstQMarginAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 18),
    _CoiFecPmInstQMarginAvg_Type()
)
coiFecPmInstQMarginAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmInstQMarginAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmInstQMarginAvg.setDescription("This object gives the average value of Instantaneous Q Margin.")
_CoiFecCurrentPmValidData_Type = TruthValue
_CoiFecCurrentPmValidData_Object = MibTableColumn
coiFecCurrentPmValidData = _CoiFecCurrentPmValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 1, 1, 19),
    _CoiFecCurrentPmValidData_Type()
)
coiFecCurrentPmValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecCurrentPmValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiFecCurrentPmValidData.setDescription("This variable indicates if the FEC layer performance monitoring data for the interval identified by coiFecPmCurrentIntervalType is valid.")
_CoiFecPmHistoryTable_ObjectIdentity = ObjectIdentity
coiFecPmHistoryTable = _CoiFecPmHistoryTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2)
)
_CoiFecPmHistoryEntry_Object = MibTableRow
coiFecPmHistoryEntry = _CoiFecPmHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1)
)
coiFecPmHistoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiFecPmHistoryIntervalType"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiFecPmIntervalNumber"),
)
if mibBuilder.loadTexts:
    coiFecPmHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryEntry.setDescription("An entry containing FEC layer performance monitoring historical interval data for Fibre Channel Controller.")
_CoiFecPmHistoryIntervalType_Type = CoiIntervalType
_CoiFecPmHistoryIntervalType_Object = MibTableColumn
coiFecPmHistoryIntervalType = _CoiFecPmHistoryIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 1),
    _CoiFecPmHistoryIntervalType_Type()
)
coiFecPmHistoryIntervalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryIntervalType.setDescription("This object gives the interval type for which FEC layer historical performance monitoring data is collected.")


class _CoiFecPmIntervalNumber_Type(Unsigned32):
    """Custom type coiFecPmIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CoiFecPmIntervalNumber_Type.__name__ = "Unsigned32"
_CoiFecPmIntervalNumber_Object = MibTableColumn
coiFecPmIntervalNumber = _CoiFecPmIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 2),
    _CoiFecPmIntervalNumber_Type()
)
coiFecPmIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFecPmIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmIntervalNumber.setDescription("This object gives the interval number for FEC layer performance monitoring data in given interval.")
_CoiFecPmHistoryCorWordErrs_Type = Counter64
_CoiFecPmHistoryCorWordErrs_Object = MibTableColumn
coiFecPmHistoryCorWordErrs = _CoiFecPmHistoryCorWordErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 3),
    _CoiFecPmHistoryCorWordErrs_Type()
)
coiFecPmHistoryCorWordErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryCorWordErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryCorWordErrs.setDescription("This object gives the number of corrected word errors.")
_CoiFecPmHistoryUncorWords_Type = Counter64
_CoiFecPmHistoryUncorWords_Object = MibTableColumn
coiFecPmHistoryUncorWords = _CoiFecPmHistoryUncorWords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 4),
    _CoiFecPmHistoryUncorWords_Type()
)
coiFecPmHistoryUncorWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryUncorWords.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryUncorWords.setDescription("This object gives the number of number of uncorrectable words encountered.")
_CoiFecPmHistoryPreFECMin_Type = DisplayString
_CoiFecPmHistoryPreFECMin_Object = MibTableColumn
coiFecPmHistoryPreFECMin = _CoiFecPmHistoryPreFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 5),
    _CoiFecPmHistoryPreFECMin_Type()
)
coiFecPmHistoryPreFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryPreFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryPreFECMin.setDescription("This object gives the minimum value of PreFEC BER.")
_CoiFecPmHistoryPreFECMax_Type = DisplayString
_CoiFecPmHistoryPreFECMax_Object = MibTableColumn
coiFecPmHistoryPreFECMax = _CoiFecPmHistoryPreFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 6),
    _CoiFecPmHistoryPreFECMax_Type()
)
coiFecPmHistoryPreFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryPreFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryPreFECMax.setDescription("This object gives the maximum value of PreFEC BER.")
_CoiFecPmHistoryPreFECAvg_Type = DisplayString
_CoiFecPmHistoryPreFECAvg_Object = MibTableColumn
coiFecPmHistoryPreFECAvg = _CoiFecPmHistoryPreFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 7),
    _CoiFecPmHistoryPreFECAvg_Type()
)
coiFecPmHistoryPreFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryPreFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryPreFECAvg.setDescription("This object gives the average value of PreFEC BER.")
_CoiFecPmHistoryPostFECMin_Type = DisplayString
_CoiFecPmHistoryPostFECMin_Object = MibTableColumn
coiFecPmHistoryPostFECMin = _CoiFecPmHistoryPostFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 8),
    _CoiFecPmHistoryPostFECMin_Type()
)
coiFecPmHistoryPostFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryPostFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryPostFECMin.setDescription("This object gives the minimum value of PostFEC BER.")
_CoiFecPmHistoryPostFECMax_Type = DisplayString
_CoiFecPmHistoryPostFECMax_Object = MibTableColumn
coiFecPmHistoryPostFECMax = _CoiFecPmHistoryPostFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 9),
    _CoiFecPmHistoryPostFECMax_Type()
)
coiFecPmHistoryPostFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryPostFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryPostFECMax.setDescription("This object gives the maximum value of PostFEC BER.")
_CoiFecPmHistoryPostFECAvg_Type = DisplayString
_CoiFecPmHistoryPostFECAvg_Object = MibTableColumn
coiFecPmHistoryPostFECAvg = _CoiFecPmHistoryPostFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 10),
    _CoiFecPmHistoryPostFECAvg_Type()
)
coiFecPmHistoryPostFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryPostFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryPostFECAvg.setDescription("This object gives the average value of PostFEC BER.")
_CoiFecPmHistoryQFactorMin_Type = DisplayString
_CoiFecPmHistoryQFactorMin_Object = MibTableColumn
coiFecPmHistoryQFactorMin = _CoiFecPmHistoryQFactorMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 11),
    _CoiFecPmHistoryQFactorMin_Type()
)
coiFecPmHistoryQFactorMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryQFactorMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryQFactorMin.setDescription("This object gives the minimum value of Q Factor.")
_CoiFecPmHistoryQFactorMax_Type = DisplayString
_CoiFecPmHistoryQFactorMax_Object = MibTableColumn
coiFecPmHistoryQFactorMax = _CoiFecPmHistoryQFactorMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 12),
    _CoiFecPmHistoryQFactorMax_Type()
)
coiFecPmHistoryQFactorMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryQFactorMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryQFactorMax.setDescription("This object gives the maximum value of Q Factor.")
_CoiFecPmHistoryQFactorAvg_Type = DisplayString
_CoiFecPmHistoryQFactorAvg_Object = MibTableColumn
coiFecPmHistoryQFactorAvg = _CoiFecPmHistoryQFactorAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 13),
    _CoiFecPmHistoryQFactorAvg_Type()
)
coiFecPmHistoryQFactorAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryQFactorAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryQFactorAvg.setDescription("This object gives the average value of Q Factor.")
_CoiFecPmHistoryQMarginMin_Type = DisplayString
_CoiFecPmHistoryQMarginMin_Object = MibTableColumn
coiFecPmHistoryQMarginMin = _CoiFecPmHistoryQMarginMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 14),
    _CoiFecPmHistoryQMarginMin_Type()
)
coiFecPmHistoryQMarginMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryQMarginMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryQMarginMin.setDescription("This object gives the minimum value of Q Margin.")
_CoiFecPmHistoryQMarginMax_Type = DisplayString
_CoiFecPmHistoryQMarginMax_Object = MibTableColumn
coiFecPmHistoryQMarginMax = _CoiFecPmHistoryQMarginMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 15),
    _CoiFecPmHistoryQMarginMax_Type()
)
coiFecPmHistoryQMarginMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryQMarginMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryQMarginMax.setDescription("This object gives the maximum value of Q Margin.")
_CoiFecPmHistoryQMarginAvg_Type = DisplayString
_CoiFecPmHistoryQMarginAvg_Object = MibTableColumn
coiFecPmHistoryQMarginAvg = _CoiFecPmHistoryQMarginAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 16),
    _CoiFecPmHistoryQMarginAvg_Type()
)
coiFecPmHistoryQMarginAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryQMarginAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryQMarginAvg.setDescription("This object gives the average value of Q Margin.")
_CoiFecPmHistoryInstQMarginMin_Type = DisplayString
_CoiFecPmHistoryInstQMarginMin_Object = MibTableColumn
coiFecPmHistoryInstQMarginMin = _CoiFecPmHistoryInstQMarginMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 17),
    _CoiFecPmHistoryInstQMarginMin_Type()
)
coiFecPmHistoryInstQMarginMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryInstQMarginMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryInstQMarginMin.setDescription("This object gives the minimum value of Instantaneous Q Margin.")
_CoiFecPmHistoryInstQMarginMax_Type = DisplayString
_CoiFecPmHistoryInstQMarginMax_Object = MibTableColumn
coiFecPmHistoryInstQMarginMax = _CoiFecPmHistoryInstQMarginMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 18),
    _CoiFecPmHistoryInstQMarginMax_Type()
)
coiFecPmHistoryInstQMarginMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryInstQMarginMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryInstQMarginMax.setDescription("This object gives the maximum value of Instantaneous Q Margin.")
_CoiFecPmHistoryInstQMarginAvg_Type = DisplayString
_CoiFecPmHistoryInstQMarginAvg_Object = MibTableColumn
coiFecPmHistoryInstQMarginAvg = _CoiFecPmHistoryInstQMarginAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 19),
    _CoiFecPmHistoryInstQMarginAvg_Type()
)
coiFecPmHistoryInstQMarginAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryInstQMarginAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryInstQMarginAvg.setDescription("This object gives the average value of Instantaneous Q Margin.")
_CoiFecPmHistoryValidData_Type = TruthValue
_CoiFecPmHistoryValidData_Object = MibTableColumn
coiFecPmHistoryValidData = _CoiFecPmHistoryValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 3, 2, 1, 20),
    _CoiFecPmHistoryValidData_Type()
)
coiFecPmHistoryValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFecPmHistoryValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiFecPmHistoryValidData.setDescription("This variable indicates if the FEC layer performance monitoring data for the interval identified by coiFecPmHistoryIntervalType is valid.")
_CoiPcsPm_ObjectIdentity = ObjectIdentity
coiPcsPm = _CoiPcsPm_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4)
)
_CoiPcsPmCurrentTable_ObjectIdentity = ObjectIdentity
coiPcsPmCurrentTable = _CoiPcsPmCurrentTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1)
)
_CoiPcsPmCurrentEntry_Object = MibTableRow
coiPcsPmCurrentEntry = _CoiPcsPmCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1)
)
coiPcsPmCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiPcsPmCurrentIntervalType"),
)
if mibBuilder.loadTexts:
    coiPcsPmCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmCurrentEntry.setDescription("An entry containing PCS layer performance monitoring current interval data for Fibre Channel Controller.")
_CoiPcsPmCurrentIntervalType_Type = CoiIntervalType
_CoiPcsPmCurrentIntervalType_Object = MibTableColumn
coiPcsPmCurrentIntervalType = _CoiPcsPmCurrentIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 1),
    _CoiPcsPmCurrentIntervalType_Type()
)
coiPcsPmCurrentIntervalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmCurrentIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmCurrentIntervalType.setDescription("This object gives the interval type for which PCS layer current performance monitoring data is collected.")
_CoiPcsPmCumBip_Type = Counter64
_CoiPcsPmCumBip_Object = MibTableColumn
coiPcsPmCumBip = _CoiPcsPmCumBip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 2),
    _CoiPcsPmCumBip_Type()
)
coiPcsPmCumBip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmCumBip.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmCumBip.setDescription("This object gives the cumulative number of BIP errors.")
_CoiPcsPmCumFrmError_Type = Counter64
_CoiPcsPmCumFrmError_Object = MibTableColumn
coiPcsPmCumFrmError = _CoiPcsPmCumFrmError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 3),
    _CoiPcsPmCumFrmError_Type()
)
coiPcsPmCumFrmError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmCumFrmError.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmCumFrmError.setDescription("This object gives the cumulative number of frame errors.")
_CoiPcsPmCumBadSh_Type = Counter64
_CoiPcsPmCumBadSh_Object = MibTableColumn
coiPcsPmCumBadSh = _CoiPcsPmCumBadSh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 4),
    _CoiPcsPmCumBadSh_Type()
)
coiPcsPmCumBadSh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmCumBadSh.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmCumBadSh.setDescription("This object gives the cumulative number of bad sync header errors.")
_CoiPcsPmEs_Type = Counter64
_CoiPcsPmEs_Object = MibTableColumn
coiPcsPmEs = _CoiPcsPmEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 5),
    _CoiPcsPmEs_Type()
)
coiPcsPmEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmEs.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmEs.setDescription("This object gives the number of errored seconds.")
_CoiPcsPmSes_Type = Counter64
_CoiPcsPmSes_Object = MibTableColumn
coiPcsPmSes = _CoiPcsPmSes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 6),
    _CoiPcsPmSes_Type()
)
coiPcsPmSes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmSes.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmSes.setDescription("This object gives the number of severely errored seconds.")
_CoiPcsPmUas_Type = Counter64
_CoiPcsPmUas_Object = MibTableColumn
coiPcsPmUas = _CoiPcsPmUas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 7),
    _CoiPcsPmUas_Type()
)
coiPcsPmUas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmUas.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmUas.setDescription("This object gives the number of unavailable seconds.")
_CoiPcsPmFarEndEs_Type = Counter64
_CoiPcsPmFarEndEs_Object = MibTableColumn
coiPcsPmFarEndEs = _CoiPcsPmFarEndEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 8),
    _CoiPcsPmFarEndEs_Type()
)
coiPcsPmFarEndEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmFarEndEs.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmFarEndEs.setDescription("This object gives the number of errored seconds on the far end.")
_CoiPcsPmFarEndSes_Type = Counter64
_CoiPcsPmFarEndSes_Object = MibTableColumn
coiPcsPmFarEndSes = _CoiPcsPmFarEndSes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 9),
    _CoiPcsPmFarEndSes_Type()
)
coiPcsPmFarEndSes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmFarEndSes.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmFarEndSes.setDescription("This object gives the number of severely errored seconds on the far end.")
_CoiPcsPmFarEndUas_Type = Counter64
_CoiPcsPmFarEndUas_Object = MibTableColumn
coiPcsPmFarEndUas = _CoiPcsPmFarEndUas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 10),
    _CoiPcsPmFarEndUas_Type()
)
coiPcsPmFarEndUas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmFarEndUas.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmFarEndUas.setDescription("This object gives the number of unavailable seconds on the far end.")
_CoiPcsCurrentPmValidData_Type = TruthValue
_CoiPcsCurrentPmValidData_Object = MibTableColumn
coiPcsCurrentPmValidData = _CoiPcsCurrentPmValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 1, 1, 11),
    _CoiPcsCurrentPmValidData_Type()
)
coiPcsCurrentPmValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsCurrentPmValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsCurrentPmValidData.setDescription("This variable indicates if the PCS layer performance monitoring data for the interval identified by coiPcsPmCurrentIntervalType is valid.")
_CoiPcsPmHistoryTable_ObjectIdentity = ObjectIdentity
coiPcsPmHistoryTable = _CoiPcsPmHistoryTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2)
)
_CoiPcsPmHistoryEntry_Object = MibTableRow
coiPcsPmHistoryEntry = _CoiPcsPmHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1)
)
coiPcsPmHistoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiPcsPmHistoryIntervalType"),
    (0, "CISCO-FIBRECHANNEL-MIB", "coiPcsPmIntervalNumber"),
)
if mibBuilder.loadTexts:
    coiPcsPmHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryEntry.setDescription("An entry containing PCS layer performance monitoring historical interval data for Fibre Channel Controller.")
_CoiPcsPmHistoryIntervalType_Type = CoiIntervalType
_CoiPcsPmHistoryIntervalType_Object = MibTableColumn
coiPcsPmHistoryIntervalType = _CoiPcsPmHistoryIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 1),
    _CoiPcsPmHistoryIntervalType_Type()
)
coiPcsPmHistoryIntervalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryIntervalType.setDescription("This object gives the interval type for which PCS layer historical performance monitoring data is collected.")


class _CoiPcsPmIntervalNumber_Type(Unsigned32):
    """Custom type coiPcsPmIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CoiPcsPmIntervalNumber_Type.__name__ = "Unsigned32"
_CoiPcsPmIntervalNumber_Object = MibTableColumn
coiPcsPmIntervalNumber = _CoiPcsPmIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 2),
    _CoiPcsPmIntervalNumber_Type()
)
coiPcsPmIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiPcsPmIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmIntervalNumber.setDescription("This object gives the interval number for PCS layer performance monitoring data in given interval.")
_CoiPcsPmHistoryCumBip_Type = Counter64
_CoiPcsPmHistoryCumBip_Object = MibTableColumn
coiPcsPmHistoryCumBip = _CoiPcsPmHistoryCumBip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 3),
    _CoiPcsPmHistoryCumBip_Type()
)
coiPcsPmHistoryCumBip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryCumBip.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryCumBip.setDescription("This object gives the cumulative number of BIP errors.")
_CoiPcsPmHistoryCumFrmError_Type = Counter64
_CoiPcsPmHistoryCumFrmError_Object = MibTableColumn
coiPcsPmHistoryCumFrmError = _CoiPcsPmHistoryCumFrmError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 4),
    _CoiPcsPmHistoryCumFrmError_Type()
)
coiPcsPmHistoryCumFrmError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryCumFrmError.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryCumFrmError.setDescription("This object gives the cumulative number of frame errors.")
_CoiPcsPmHistoryCumBadSh_Type = Counter64
_CoiPcsPmHistoryCumBadSh_Object = MibTableColumn
coiPcsPmHistoryCumBadSh = _CoiPcsPmHistoryCumBadSh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 5),
    _CoiPcsPmHistoryCumBadSh_Type()
)
coiPcsPmHistoryCumBadSh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryCumBadSh.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryCumBadSh.setDescription("This object gives the cumulative number of bad sync header errors.")
_CoiPcsPmHistoryEs_Type = Counter64
_CoiPcsPmHistoryEs_Object = MibTableColumn
coiPcsPmHistoryEs = _CoiPcsPmHistoryEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 6),
    _CoiPcsPmHistoryEs_Type()
)
coiPcsPmHistoryEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryEs.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryEs.setDescription("This object gives the number of errored seconds.")
_CoiPcsPmHistorySes_Type = Counter64
_CoiPcsPmHistorySes_Object = MibTableColumn
coiPcsPmHistorySes = _CoiPcsPmHistorySes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 7),
    _CoiPcsPmHistorySes_Type()
)
coiPcsPmHistorySes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistorySes.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistorySes.setDescription("This object gives the number of severely errored seconds.")
_CoiPcsPmHistoryUas_Type = Counter64
_CoiPcsPmHistoryUas_Object = MibTableColumn
coiPcsPmHistoryUas = _CoiPcsPmHistoryUas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 8),
    _CoiPcsPmHistoryUas_Type()
)
coiPcsPmHistoryUas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryUas.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryUas.setDescription("This object gives the number of unavailable seconds.")
_CoiPcsPmHistoryEsFe_Type = Counter64
_CoiPcsPmHistoryEsFe_Object = MibTableColumn
coiPcsPmHistoryEsFe = _CoiPcsPmHistoryEsFe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 9),
    _CoiPcsPmHistoryEsFe_Type()
)
coiPcsPmHistoryEsFe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryEsFe.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryEsFe.setDescription("This object gives the number of errored seconds on the far end.")
_CoiPcsPmHistorySesFe_Type = Counter64
_CoiPcsPmHistorySesFe_Object = MibTableColumn
coiPcsPmHistorySesFe = _CoiPcsPmHistorySesFe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 10),
    _CoiPcsPmHistorySesFe_Type()
)
coiPcsPmHistorySesFe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistorySesFe.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistorySesFe.setDescription("This object gives the number of severely errored seconds on the far end.")
_CoiPcsPmHistoryUasFe_Type = Counter64
_CoiPcsPmHistoryUasFe_Object = MibTableColumn
coiPcsPmHistoryUasFe = _CoiPcsPmHistoryUasFe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 11),
    _CoiPcsPmHistoryUasFe_Type()
)
coiPcsPmHistoryUasFe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryUasFe.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryUasFe.setDescription("This object gives the number of unavailable seconds on the far end.")
_CoiPcsPmHistoryValidData_Type = TruthValue
_CoiPcsPmHistoryValidData_Object = MibTableColumn
coiPcsPmHistoryValidData = _CoiPcsPmHistoryValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 1, 4, 2, 1, 12),
    _CoiPcsPmHistoryValidData_Type()
)
coiPcsPmHistoryValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiPcsPmHistoryValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiPcsPmHistoryValidData.setDescription("This variable indicates if the PCS layer performance monitoring data for the interval identified by coiPcsPmHistoryIntervalType is valid.")
_CiscoFibreChanMIBConformance_ObjectIdentity = ObjectIdentity
ciscoFibreChanMIBConformance = _CiscoFibreChanMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 2)
)
_CiscoFibreChanMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoFibreChanMIBCompliances = _CiscoFibreChanMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 2, 1)
)
_CiscoFibreChanMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFibreChanMIBGroups = _CiscoFibreChanMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1053, 2, 2)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIBRECHANNEL-MIB",
    **{"CoiIntervalType": CoiIntervalType,
       "ciscoFibreChanMIB": ciscoFibreChanMIB,
       "ciscoFibreChanMIBNotifs": ciscoFibreChanMIBNotifs,
       "ciscoFibreChanMIBObjects": ciscoFibreChanMIBObjects,
       "coiFibreChanController": coiFibreChanController,
       "coiFibreChanControllerTable": coiFibreChanControllerTable,
       "coiFibreChanControllerEntry": coiFibreChanControllerEntry,
       "coiFibreChanControllerAdminStatus": coiFibreChanControllerAdminStatus,
       "coiFibreChanControllerOperStatus": coiFibreChanControllerOperStatus,
       "coiFibreChanControllerLoopbackInfo": coiFibreChanControllerLoopbackInfo,
       "coiFibreChanControllerAlarmStatus": coiFibreChanControllerAlarmStatus,
       "coiFcPm": coiFcPm,
       "coiFcPmCurrentTable": coiFcPmCurrentTable,
       "coiFcPmCurrentEntry": coiFcPmCurrentEntry,
       "coiFcPmCurrentIntervalType": coiFcPmCurrentIntervalType,
       "coiFcPmIfInOctets": coiFcPmIfInOctets,
       "coiFcPmRxTotalPkts": coiFcPmRxTotalPkts,
       "coiFcPmIfInErrors": coiFcPmIfInErrors,
       "coiFcPmRxBadFcs": coiFcPmRxBadFcs,
       "coiFcPmRxFramesTooShort": coiFcPmRxFramesTooShort,
       "coiFcPmRxFramesTooLong": coiFcPmRxFramesTooLong,
       "coiFcPmIfOutOctets": coiFcPmIfOutOctets,
       "coiFcPmTxTotalPkts": coiFcPmTxTotalPkts,
       "coiFcPmTxBadFcs": coiFcPmTxBadFcs,
       "coiFcPmTxFramesTooShort": coiFcPmTxFramesTooShort,
       "coiFcPmTxFramesTooLong": coiFcPmTxFramesTooLong,
       "coiFcCurrentPmValidData": coiFcCurrentPmValidData,
       "coiFcPmHistoryTable": coiFcPmHistoryTable,
       "coiFcPmHistoryEntry": coiFcPmHistoryEntry,
       "coiFcPmHistoryIntervalType": coiFcPmHistoryIntervalType,
       "coiFcPmIntervalNumber": coiFcPmIntervalNumber,
       "coiFcPmHistoryIfInOctets": coiFcPmHistoryIfInOctets,
       "coiFcPmHistoryRxTotalPkts": coiFcPmHistoryRxTotalPkts,
       "coiFcPmHistoryIfInErrors": coiFcPmHistoryIfInErrors,
       "coiFcPmHistoryRxBadFcs": coiFcPmHistoryRxBadFcs,
       "coiFcPmHistoryRxFramesTooShort": coiFcPmHistoryRxFramesTooShort,
       "coiFcPmHistoryRxFramesTooLong": coiFcPmHistoryRxFramesTooLong,
       "coiFcPmHistoryIfOutOctets": coiFcPmHistoryIfOutOctets,
       "coiFcPmHistoryTxTotalPkts": coiFcPmHistoryTxTotalPkts,
       "coiFcPmHistoryTxBadFcs": coiFcPmHistoryTxBadFcs,
       "coiFcPmHistoryTxFramesTooShort": coiFcPmHistoryTxFramesTooShort,
       "coiFcPmHistoryTxFramesTooLong": coiFcPmHistoryTxFramesTooLong,
       "coiFcPmHistoryValidData": coiFcPmHistoryValidData,
       "coiFecPm": coiFecPm,
       "coiFecPmCurrentTable": coiFecPmCurrentTable,
       "coiFecPmCurrentEntry": coiFecPmCurrentEntry,
       "coiFecPmCurrentIntervalType": coiFecPmCurrentIntervalType,
       "coiFecPmCorWordErrs": coiFecPmCorWordErrs,
       "coiFecPmUncorWords": coiFecPmUncorWords,
       "coiFecPmPreFECMin": coiFecPmPreFECMin,
       "coiFecPmPreFECMax": coiFecPmPreFECMax,
       "coiFecPmPreFECAvg": coiFecPmPreFECAvg,
       "coiFecPmPostFECMin": coiFecPmPostFECMin,
       "coiFecPmPostFECMax": coiFecPmPostFECMax,
       "coiFecPmPostFECAvg": coiFecPmPostFECAvg,
       "coiFecPmQFactorMin": coiFecPmQFactorMin,
       "coiFecPmQFactorMax": coiFecPmQFactorMax,
       "coiFecPmQFactorAvg": coiFecPmQFactorAvg,
       "coiFecPmQMarginMin": coiFecPmQMarginMin,
       "coiFecPmQMarginMax": coiFecPmQMarginMax,
       "coiFecPmQMarginAvg": coiFecPmQMarginAvg,
       "coiFecPmInstQMarginMin": coiFecPmInstQMarginMin,
       "coiFecPmInstQMarginMax": coiFecPmInstQMarginMax,
       "coiFecPmInstQMarginAvg": coiFecPmInstQMarginAvg,
       "coiFecCurrentPmValidData": coiFecCurrentPmValidData,
       "coiFecPmHistoryTable": coiFecPmHistoryTable,
       "coiFecPmHistoryEntry": coiFecPmHistoryEntry,
       "coiFecPmHistoryIntervalType": coiFecPmHistoryIntervalType,
       "coiFecPmIntervalNumber": coiFecPmIntervalNumber,
       "coiFecPmHistoryCorWordErrs": coiFecPmHistoryCorWordErrs,
       "coiFecPmHistoryUncorWords": coiFecPmHistoryUncorWords,
       "coiFecPmHistoryPreFECMin": coiFecPmHistoryPreFECMin,
       "coiFecPmHistoryPreFECMax": coiFecPmHistoryPreFECMax,
       "coiFecPmHistoryPreFECAvg": coiFecPmHistoryPreFECAvg,
       "coiFecPmHistoryPostFECMin": coiFecPmHistoryPostFECMin,
       "coiFecPmHistoryPostFECMax": coiFecPmHistoryPostFECMax,
       "coiFecPmHistoryPostFECAvg": coiFecPmHistoryPostFECAvg,
       "coiFecPmHistoryQFactorMin": coiFecPmHistoryQFactorMin,
       "coiFecPmHistoryQFactorMax": coiFecPmHistoryQFactorMax,
       "coiFecPmHistoryQFactorAvg": coiFecPmHistoryQFactorAvg,
       "coiFecPmHistoryQMarginMin": coiFecPmHistoryQMarginMin,
       "coiFecPmHistoryQMarginMax": coiFecPmHistoryQMarginMax,
       "coiFecPmHistoryQMarginAvg": coiFecPmHistoryQMarginAvg,
       "coiFecPmHistoryInstQMarginMin": coiFecPmHistoryInstQMarginMin,
       "coiFecPmHistoryInstQMarginMax": coiFecPmHistoryInstQMarginMax,
       "coiFecPmHistoryInstQMarginAvg": coiFecPmHistoryInstQMarginAvg,
       "coiFecPmHistoryValidData": coiFecPmHistoryValidData,
       "coiPcsPm": coiPcsPm,
       "coiPcsPmCurrentTable": coiPcsPmCurrentTable,
       "coiPcsPmCurrentEntry": coiPcsPmCurrentEntry,
       "coiPcsPmCurrentIntervalType": coiPcsPmCurrentIntervalType,
       "coiPcsPmCumBip": coiPcsPmCumBip,
       "coiPcsPmCumFrmError": coiPcsPmCumFrmError,
       "coiPcsPmCumBadSh": coiPcsPmCumBadSh,
       "coiPcsPmEs": coiPcsPmEs,
       "coiPcsPmSes": coiPcsPmSes,
       "coiPcsPmUas": coiPcsPmUas,
       "coiPcsPmFarEndEs": coiPcsPmFarEndEs,
       "coiPcsPmFarEndSes": coiPcsPmFarEndSes,
       "coiPcsPmFarEndUas": coiPcsPmFarEndUas,
       "coiPcsCurrentPmValidData": coiPcsCurrentPmValidData,
       "coiPcsPmHistoryTable": coiPcsPmHistoryTable,
       "coiPcsPmHistoryEntry": coiPcsPmHistoryEntry,
       "coiPcsPmHistoryIntervalType": coiPcsPmHistoryIntervalType,
       "coiPcsPmIntervalNumber": coiPcsPmIntervalNumber,
       "coiPcsPmHistoryCumBip": coiPcsPmHistoryCumBip,
       "coiPcsPmHistoryCumFrmError": coiPcsPmHistoryCumFrmError,
       "coiPcsPmHistoryCumBadSh": coiPcsPmHistoryCumBadSh,
       "coiPcsPmHistoryEs": coiPcsPmHistoryEs,
       "coiPcsPmHistorySes": coiPcsPmHistorySes,
       "coiPcsPmHistoryUas": coiPcsPmHistoryUas,
       "coiPcsPmHistoryEsFe": coiPcsPmHistoryEsFe,
       "coiPcsPmHistorySesFe": coiPcsPmHistorySesFe,
       "coiPcsPmHistoryUasFe": coiPcsPmHistoryUasFe,
       "coiPcsPmHistoryValidData": coiPcsPmHistoryValidData,
       "ciscoFibreChanMIBConformance": ciscoFibreChanMIBConformance,
       "ciscoFibreChanMIBCompliances": ciscoFibreChanMIBCompliances,
       "ciscoFibreChanMIBGroups": ciscoFibreChanMIBGroups}
)
