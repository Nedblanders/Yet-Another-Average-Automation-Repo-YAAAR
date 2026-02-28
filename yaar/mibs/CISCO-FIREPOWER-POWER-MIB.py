# SNMP MIB module (CISCO-FIREPOWER-POWER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-POWER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:27:24 2026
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

(CfprManagedObjectDn,
 CfprManagedObjectId,
 ciscoFirepowerMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-MIB",
    "CfprManagedObjectDn",
    "CfprManagedObjectId",
    "ciscoFirepowerMIBObjects")

(CfprPolicyPolicyOwner,
 CfprPowerCapAction,
 CfprPowerChThrAction,
 CfprPowerGroupState,
 CfprPowerGroupStatsHistThresholded,
 CfprPowerGroupStatsThresholded,
 CfprPowerLockState,
 CfprPowerMemberState,
 CfprPowerMgmtStyle,
 CfprPowerOperState,
 CfprPowerPrioritySharing,
 CfprPowerProfilingMethod,
 CfprPowerPsuLineMode,
 CfprPowerPsuState,
 CfprPowerReallocation,
 CfprPowerReqConflict) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprPolicyPolicyOwner",
    "CfprPowerCapAction",
    "CfprPowerChThrAction",
    "CfprPowerGroupState",
    "CfprPowerGroupStatsHistThresholded",
    "CfprPowerGroupStatsThresholded",
    "CfprPowerLockState",
    "CfprPowerMemberState",
    "CfprPowerMgmtStyle",
    "CfprPowerOperState",
    "CfprPowerPrioritySharing",
    "CfprPowerProfilingMethod",
    "CfprPowerPsuLineMode",
    "CfprPowerPsuState",
    "CfprPowerReallocation",
    "CfprPowerReqConflict")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoAlarmSeverity,
 CiscoInetAddressMask,
 CiscoNetworkAddress,
 TimeIntervalSec,
 Unsigned64) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity",
    "CiscoInetAddressMask",
    "CiscoNetworkAddress",
    "TimeIntervalSec",
    "Unsigned64")

(InetAddressIPv4,
 InetAddressIPv6) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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
 MacAddress,
 PhysAddress,
 RowPointer,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cfprPowerObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64)
)
if mibBuilder.loadTexts:
    cfprPowerObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprPowerObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprPowerObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprPowerObjects.setDescription("MIB representation of the Cisco Firepower POWER management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprPowerBudgetTable_Object = MibTable
cfprPowerBudgetTable = _CfprPowerBudgetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1)
)
if mibBuilder.loadTexts:
    cfprPowerBudgetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetTable.setDescription("Cisco Firepower power:Budget managed object table")
_CfprPowerBudgetEntry_Object = MibTableRow
cfprPowerBudgetEntry = _CfprPowerBudgetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1)
)
cfprPowerBudgetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerBudgetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerBudgetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetEntry.setDescription("Entry for the cfprPowerBudgetTable table.")
_CfprPowerBudgetInstanceId_Type = CfprManagedObjectId
_CfprPowerBudgetInstanceId_Object = MibTableColumn
cfprPowerBudgetInstanceId = _CfprPowerBudgetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 1),
    _CfprPowerBudgetInstanceId_Type()
)
cfprPowerBudgetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerBudgetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerBudgetDn_Type = CfprManagedObjectDn
_CfprPowerBudgetDn_Object = MibTableColumn
cfprPowerBudgetDn = _CfprPowerBudgetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 2),
    _CfprPowerBudgetDn_Type()
)
cfprPowerBudgetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetDn.setDescription("Cisco Firepower power:Budget:dn managed object property")
_CfprPowerBudgetRn_Type = SnmpAdminString
_CfprPowerBudgetRn_Object = MibTableColumn
cfprPowerBudgetRn = _CfprPowerBudgetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 3),
    _CfprPowerBudgetRn_Type()
)
cfprPowerBudgetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetRn.setDescription("Cisco Firepower power:Budget:rn managed object property")
_CfprPowerBudgetAdminCommitted_Type = Gauge32
_CfprPowerBudgetAdminCommitted_Object = MibTableColumn
cfprPowerBudgetAdminCommitted = _CfprPowerBudgetAdminCommitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 4),
    _CfprPowerBudgetAdminCommitted_Type()
)
cfprPowerBudgetAdminCommitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminCommitted.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminCommitted.setDescription("Cisco Firepower power:Budget:adminCommitted managed object property")
_CfprPowerBudgetAdminFPLockState_Type = CfprPowerLockState
_CfprPowerBudgetAdminFPLockState_Object = MibTableColumn
cfprPowerBudgetAdminFPLockState = _CfprPowerBudgetAdminFPLockState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 5),
    _CfprPowerBudgetAdminFPLockState_Type()
)
cfprPowerBudgetAdminFPLockState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminFPLockState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminFPLockState.setDescription("Cisco Firepower power:Budget:adminFPLockState managed object property")
_CfprPowerBudgetAdminPeak_Type = Gauge32
_CfprPowerBudgetAdminPeak_Object = MibTableColumn
cfprPowerBudgetAdminPeak = _CfprPowerBudgetAdminPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 6),
    _CfprPowerBudgetAdminPeak_Type()
)
cfprPowerBudgetAdminPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminPeak.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminPeak.setDescription("Cisco Firepower power:Budget:adminPeak managed object property")
_CfprPowerBudgetAdminPeakNew_Type = Gauge32
_CfprPowerBudgetAdminPeakNew_Object = MibTableColumn
cfprPowerBudgetAdminPeakNew = _CfprPowerBudgetAdminPeakNew_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 7),
    _CfprPowerBudgetAdminPeakNew_Type()
)
cfprPowerBudgetAdminPeakNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminPeakNew.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetAdminPeakNew.setDescription("Cisco Firepower power:Budget:adminPeakNew managed object property")
_CfprPowerBudgetBootPower_Type = Gauge32
_CfprPowerBudgetBootPower_Object = MibTableColumn
cfprPowerBudgetBootPower = _CfprPowerBudgetBootPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 8),
    _CfprPowerBudgetBootPower_Type()
)
cfprPowerBudgetBootPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetBootPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetBootPower.setDescription("Cisco Firepower power:Budget:bootPower managed object property")
_CfprPowerBudgetCapAction_Type = CfprPowerCapAction
_CfprPowerBudgetCapAction_Object = MibTableColumn
cfprPowerBudgetCapAction = _CfprPowerBudgetCapAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 9),
    _CfprPowerBudgetCapAction_Type()
)
cfprPowerBudgetCapAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetCapAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetCapAction.setDescription("Cisco Firepower power:Budget:capAction managed object property")
_CfprPowerBudgetCatalogPower_Type = Gauge32
_CfprPowerBudgetCatalogPower_Object = MibTableColumn
cfprPowerBudgetCatalogPower = _CfprPowerBudgetCatalogPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 10),
    _CfprPowerBudgetCatalogPower_Type()
)
cfprPowerBudgetCatalogPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetCatalogPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetCatalogPower.setDescription("Cisco Firepower power:Budget:catalogPower managed object property")
_CfprPowerBudgetChRsrvdPower_Type = Gauge32
_CfprPowerBudgetChRsrvdPower_Object = MibTableColumn
cfprPowerBudgetChRsrvdPower = _CfprPowerBudgetChRsrvdPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 11),
    _CfprPowerBudgetChRsrvdPower_Type()
)
cfprPowerBudgetChRsrvdPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetChRsrvdPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetChRsrvdPower.setDescription("Cisco Firepower power:Budget:chRsrvdPower managed object property")
_CfprPowerBudgetCurrentPower_Type = Gauge32
_CfprPowerBudgetCurrentPower_Object = MibTableColumn
cfprPowerBudgetCurrentPower = _CfprPowerBudgetCurrentPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 12),
    _CfprPowerBudgetCurrentPower_Type()
)
cfprPowerBudgetCurrentPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetCurrentPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetCurrentPower.setDescription("Cisco Firepower power:Budget:currentPower managed object property")
_CfprPowerBudgetDynRealloc_Type = CfprPowerReallocation
_CfprPowerBudgetDynRealloc_Object = MibTableColumn
cfprPowerBudgetDynRealloc = _CfprPowerBudgetDynRealloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 13),
    _CfprPowerBudgetDynRealloc_Type()
)
cfprPowerBudgetDynRealloc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetDynRealloc.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetDynRealloc.setDescription("Cisco Firepower power:Budget:dynRealloc managed object property")
_CfprPowerBudgetGroupName_Type = SnmpAdminString
_CfprPowerBudgetGroupName_Object = MibTableColumn
cfprPowerBudgetGroupName = _CfprPowerBudgetGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 14),
    _CfprPowerBudgetGroupName_Type()
)
cfprPowerBudgetGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetGroupName.setDescription("Cisco Firepower power:Budget:groupName managed object property")
_CfprPowerBudgetIdlePower_Type = Gauge32
_CfprPowerBudgetIdlePower_Object = MibTableColumn
cfprPowerBudgetIdlePower = _CfprPowerBudgetIdlePower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 15),
    _CfprPowerBudgetIdlePower_Type()
)
cfprPowerBudgetIdlePower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetIdlePower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetIdlePower.setDescription("Cisco Firepower power:Budget:idlePower managed object property")
_CfprPowerBudgetMaxPower_Type = Gauge32
_CfprPowerBudgetMaxPower_Object = MibTableColumn
cfprPowerBudgetMaxPower = _CfprPowerBudgetMaxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 16),
    _CfprPowerBudgetMaxPower_Type()
)
cfprPowerBudgetMaxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetMaxPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetMaxPower.setDescription("Cisco Firepower power:Budget:maxPower managed object property")
_CfprPowerBudgetMinPower_Type = Gauge32
_CfprPowerBudgetMinPower_Object = MibTableColumn
cfprPowerBudgetMinPower = _CfprPowerBudgetMinPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 17),
    _CfprPowerBudgetMinPower_Type()
)
cfprPowerBudgetMinPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetMinPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetMinPower.setDescription("Cisco Firepower power:Budget:minPower managed object property")
_CfprPowerBudgetOperCommitted_Type = Gauge32
_CfprPowerBudgetOperCommitted_Object = MibTableColumn
cfprPowerBudgetOperCommitted = _CfprPowerBudgetOperCommitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 18),
    _CfprPowerBudgetOperCommitted_Type()
)
cfprPowerBudgetOperCommitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperCommitted.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperCommitted.setDescription("Cisco Firepower power:Budget:operCommitted managed object property")
_CfprPowerBudgetOperFPLockState_Type = CfprPowerLockState
_CfprPowerBudgetOperFPLockState_Object = MibTableColumn
cfprPowerBudgetOperFPLockState = _CfprPowerBudgetOperFPLockState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 19),
    _CfprPowerBudgetOperFPLockState_Type()
)
cfprPowerBudgetOperFPLockState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperFPLockState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperFPLockState.setDescription("Cisco Firepower power:Budget:operFPLockState managed object property")
_CfprPowerBudgetOperMin_Type = Gauge32
_CfprPowerBudgetOperMin_Object = MibTableColumn
cfprPowerBudgetOperMin = _CfprPowerBudgetOperMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 20),
    _CfprPowerBudgetOperMin_Type()
)
cfprPowerBudgetOperMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperMin.setDescription("Cisco Firepower power:Budget:operMin managed object property")
_CfprPowerBudgetOperPeak_Type = Gauge32
_CfprPowerBudgetOperPeak_Object = MibTableColumn
cfprPowerBudgetOperPeak = _CfprPowerBudgetOperPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 21),
    _CfprPowerBudgetOperPeak_Type()
)
cfprPowerBudgetOperPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperPeak.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperPeak.setDescription("Cisco Firepower power:Budget:operPeak managed object property")
_CfprPowerBudgetOperProfMethod_Type = CfprPowerProfilingMethod
_CfprPowerBudgetOperProfMethod_Object = MibTableColumn
cfprPowerBudgetOperProfMethod = _CfprPowerBudgetOperProfMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 22),
    _CfprPowerBudgetOperProfMethod_Type()
)
cfprPowerBudgetOperProfMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperProfMethod.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperProfMethod.setDescription("Cisco Firepower power:Budget:operProfMethod managed object property")
_CfprPowerBudgetOperState_Type = CfprPowerOperState
_CfprPowerBudgetOperState_Object = MibTableColumn
cfprPowerBudgetOperState = _CfprPowerBudgetOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 23),
    _CfprPowerBudgetOperState_Type()
)
cfprPowerBudgetOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetOperState.setDescription("Cisco Firepower power:Budget:operState managed object property")
_CfprPowerBudgetPrio_Type = Gauge32
_CfprPowerBudgetPrio_Object = MibTableColumn
cfprPowerBudgetPrio = _CfprPowerBudgetPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 24),
    _CfprPowerBudgetPrio_Type()
)
cfprPowerBudgetPrio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetPrio.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetPrio.setDescription("Cisco Firepower power:Budget:prio managed object property")
_CfprPowerBudgetProfMethod_Type = CfprPowerProfilingMethod
_CfprPowerBudgetProfMethod_Object = MibTableColumn
cfprPowerBudgetProfMethod = _CfprPowerBudgetProfMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 25),
    _CfprPowerBudgetProfMethod_Type()
)
cfprPowerBudgetProfMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetProfMethod.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetProfMethod.setDescription("Cisco Firepower power:Budget:profMethod managed object property")
_CfprPowerBudgetProfiling_Type = TruthValue
_CfprPowerBudgetProfiling_Object = MibTableColumn
cfprPowerBudgetProfiling = _CfprPowerBudgetProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 26),
    _CfprPowerBudgetProfiling_Type()
)
cfprPowerBudgetProfiling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetProfiling.setDescription("Cisco Firepower power:Budget:profiling managed object property")
_CfprPowerBudgetPsuCapacity_Type = Gauge32
_CfprPowerBudgetPsuCapacity_Object = MibTableColumn
cfprPowerBudgetPsuCapacity = _CfprPowerBudgetPsuCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 27),
    _CfprPowerBudgetPsuCapacity_Type()
)
cfprPowerBudgetPsuCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetPsuCapacity.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetPsuCapacity.setDescription("Cisco Firepower power:Budget:psuCapacity managed object property")
_CfprPowerBudgetPsuLineMode_Type = CfprPowerPsuLineMode
_CfprPowerBudgetPsuLineMode_Object = MibTableColumn
cfprPowerBudgetPsuLineMode = _CfprPowerBudgetPsuLineMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 28),
    _CfprPowerBudgetPsuLineMode_Type()
)
cfprPowerBudgetPsuLineMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetPsuLineMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetPsuLineMode.setDescription("Cisco Firepower power:Budget:psuLineMode managed object property")
_CfprPowerBudgetPsuState_Type = CfprPowerPsuState
_CfprPowerBudgetPsuState_Object = MibTableColumn
cfprPowerBudgetPsuState = _CfprPowerBudgetPsuState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 29),
    _CfprPowerBudgetPsuState_Type()
)
cfprPowerBudgetPsuState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetPsuState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetPsuState.setDescription("Cisco Firepower power:Budget:psuState managed object property")
_CfprPowerBudgetScaledWt_Type = Gauge32
_CfprPowerBudgetScaledWt_Object = MibTableColumn
cfprPowerBudgetScaledWt = _CfprPowerBudgetScaledWt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 30),
    _CfprPowerBudgetScaledWt_Type()
)
cfprPowerBudgetScaledWt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetScaledWt.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetScaledWt.setDescription("Cisco Firepower power:Budget:scaledWt managed object property")
_CfprPowerBudgetStyle_Type = CfprPowerMgmtStyle
_CfprPowerBudgetStyle_Object = MibTableColumn
cfprPowerBudgetStyle = _CfprPowerBudgetStyle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 31),
    _CfprPowerBudgetStyle_Type()
)
cfprPowerBudgetStyle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetStyle.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetStyle.setDescription("Cisco Firepower power:Budget:style managed object property")
_CfprPowerBudgetUpdateTime_Type = DateAndTime
_CfprPowerBudgetUpdateTime_Object = MibTableColumn
cfprPowerBudgetUpdateTime = _CfprPowerBudgetUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 32),
    _CfprPowerBudgetUpdateTime_Type()
)
cfprPowerBudgetUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetUpdateTime.setDescription("Cisco Firepower power:Budget:updateTime managed object property")
_CfprPowerBudgetWeight_Type = Gauge32
_CfprPowerBudgetWeight_Object = MibTableColumn
cfprPowerBudgetWeight = _CfprPowerBudgetWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 1, 1, 33),
    _CfprPowerBudgetWeight_Type()
)
cfprPowerBudgetWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerBudgetWeight.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerBudgetWeight.setDescription("Cisco Firepower power:Budget:weight managed object property")
_CfprPowerChassisMemberTable_Object = MibTable
cfprPowerChassisMemberTable = _CfprPowerChassisMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2)
)
if mibBuilder.loadTexts:
    cfprPowerChassisMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberTable.setDescription("Cisco Firepower power:ChassisMember managed object table")
_CfprPowerChassisMemberEntry_Object = MibTableRow
cfprPowerChassisMemberEntry = _CfprPowerChassisMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2, 1)
)
cfprPowerChassisMemberEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerChassisMemberInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerChassisMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberEntry.setDescription("Entry for the cfprPowerChassisMemberTable table.")
_CfprPowerChassisMemberInstanceId_Type = CfprManagedObjectId
_CfprPowerChassisMemberInstanceId_Object = MibTableColumn
cfprPowerChassisMemberInstanceId = _CfprPowerChassisMemberInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2, 1, 1),
    _CfprPowerChassisMemberInstanceId_Type()
)
cfprPowerChassisMemberInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerChassisMemberDn_Type = CfprManagedObjectDn
_CfprPowerChassisMemberDn_Object = MibTableColumn
cfprPowerChassisMemberDn = _CfprPowerChassisMemberDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2, 1, 2),
    _CfprPowerChassisMemberDn_Type()
)
cfprPowerChassisMemberDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberDn.setDescription("Cisco Firepower power:ChassisMember:dn managed object property")
_CfprPowerChassisMemberRn_Type = SnmpAdminString
_CfprPowerChassisMemberRn_Object = MibTableColumn
cfprPowerChassisMemberRn = _CfprPowerChassisMemberRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2, 1, 3),
    _CfprPowerChassisMemberRn_Type()
)
cfprPowerChassisMemberRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberRn.setDescription("Cisco Firepower power:ChassisMember:rn managed object property")
_CfprPowerChassisMemberId_Type = Gauge32
_CfprPowerChassisMemberId_Object = MibTableColumn
cfprPowerChassisMemberId = _CfprPowerChassisMemberId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2, 1, 4),
    _CfprPowerChassisMemberId_Type()
)
cfprPowerChassisMemberId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberId.setDescription("Cisco Firepower power:ChassisMember:id managed object property")
_CfprPowerChassisMemberOperState_Type = CfprPowerMemberState
_CfprPowerChassisMemberOperState_Object = MibTableColumn
cfprPowerChassisMemberOperState = _CfprPowerChassisMemberOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 2, 1, 5),
    _CfprPowerChassisMemberOperState_Type()
)
cfprPowerChassisMemberOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerChassisMemberOperState.setDescription("Cisco Firepower power:ChassisMember:operState managed object property")
_CfprPowerEpTable_Object = MibTable
cfprPowerEpTable = _CfprPowerEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 3)
)
if mibBuilder.loadTexts:
    cfprPowerEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerEpTable.setDescription("Cisco Firepower power:Ep managed object table")
_CfprPowerEpEntry_Object = MibTableRow
cfprPowerEpEntry = _CfprPowerEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 3, 1)
)
cfprPowerEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerEpEntry.setDescription("Entry for the cfprPowerEpTable table.")
_CfprPowerEpInstanceId_Type = CfprManagedObjectId
_CfprPowerEpInstanceId_Object = MibTableColumn
cfprPowerEpInstanceId = _CfprPowerEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 3, 1, 1),
    _CfprPowerEpInstanceId_Type()
)
cfprPowerEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerEpDn_Type = CfprManagedObjectDn
_CfprPowerEpDn_Object = MibTableColumn
cfprPowerEpDn = _CfprPowerEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 3, 1, 2),
    _CfprPowerEpDn_Type()
)
cfprPowerEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerEpDn.setDescription("Cisco Firepower power:Ep:dn managed object property")
_CfprPowerEpRn_Type = SnmpAdminString
_CfprPowerEpRn_Object = MibTableColumn
cfprPowerEpRn = _CfprPowerEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 3, 1, 3),
    _CfprPowerEpRn_Type()
)
cfprPowerEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerEpRn.setDescription("Cisco Firepower power:Ep:rn managed object property")
_CfprPowerGroupTable_Object = MibTable
cfprPowerGroupTable = _CfprPowerGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4)
)
if mibBuilder.loadTexts:
    cfprPowerGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupTable.setDescription("Cisco Firepower power:Group managed object table")
_CfprPowerGroupEntry_Object = MibTableRow
cfprPowerGroupEntry = _CfprPowerGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1)
)
cfprPowerGroupEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerGroupInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupEntry.setDescription("Entry for the cfprPowerGroupTable table.")
_CfprPowerGroupInstanceId_Type = CfprManagedObjectId
_CfprPowerGroupInstanceId_Object = MibTableColumn
cfprPowerGroupInstanceId = _CfprPowerGroupInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 1),
    _CfprPowerGroupInstanceId_Type()
)
cfprPowerGroupInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerGroupInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerGroupDn_Type = CfprManagedObjectDn
_CfprPowerGroupDn_Object = MibTableColumn
cfprPowerGroupDn = _CfprPowerGroupDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 2),
    _CfprPowerGroupDn_Type()
)
cfprPowerGroupDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupDn.setDescription("Cisco Firepower power:Group:dn managed object property")
_CfprPowerGroupRn_Type = SnmpAdminString
_CfprPowerGroupRn_Object = MibTableColumn
cfprPowerGroupRn = _CfprPowerGroupRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 3),
    _CfprPowerGroupRn_Type()
)
cfprPowerGroupRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupRn.setDescription("Cisco Firepower power:Group:rn managed object property")
_CfprPowerGroupAdminCommitted_Type = Gauge32
_CfprPowerGroupAdminCommitted_Object = MibTableColumn
cfprPowerGroupAdminCommitted = _CfprPowerGroupAdminCommitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 4),
    _CfprPowerGroupAdminCommitted_Type()
)
cfprPowerGroupAdminCommitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdminCommitted.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdminCommitted.setDescription("Cisco Firepower power:Group:adminCommitted managed object property")
_CfprPowerGroupAdminPeak_Type = Gauge32
_CfprPowerGroupAdminPeak_Object = MibTableColumn
cfprPowerGroupAdminPeak = _CfprPowerGroupAdminPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 5),
    _CfprPowerGroupAdminPeak_Type()
)
cfprPowerGroupAdminPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdminPeak.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdminPeak.setDescription("Cisco Firepower power:Group:adminPeak managed object property")
_CfprPowerGroupCurReqPower_Type = Gauge32
_CfprPowerGroupCurReqPower_Object = MibTableColumn
cfprPowerGroupCurReqPower = _CfprPowerGroupCurReqPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 6),
    _CfprPowerGroupCurReqPower_Type()
)
cfprPowerGroupCurReqPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupCurReqPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupCurReqPower.setDescription("Cisco Firepower power:Group:curReqPower managed object property")
_CfprPowerGroupCurrentPower_Type = Gauge32
_CfprPowerGroupCurrentPower_Object = MibTableColumn
cfprPowerGroupCurrentPower = _CfprPowerGroupCurrentPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 7),
    _CfprPowerGroupCurrentPower_Type()
)
cfprPowerGroupCurrentPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupCurrentPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupCurrentPower.setDescription("Cisco Firepower power:Group:currentPower managed object property")
_CfprPowerGroupDescr_Type = SnmpAdminString
_CfprPowerGroupDescr_Object = MibTableColumn
cfprPowerGroupDescr = _CfprPowerGroupDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 8),
    _CfprPowerGroupDescr_Type()
)
cfprPowerGroupDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupDescr.setDescription("Cisco Firepower power:Group:descr managed object property")
_CfprPowerGroupFltAggr_Type = Unsigned64
_CfprPowerGroupFltAggr_Object = MibTableColumn
cfprPowerGroupFltAggr = _CfprPowerGroupFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 9),
    _CfprPowerGroupFltAggr_Type()
)
cfprPowerGroupFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupFltAggr.setDescription("Cisco Firepower power:Group:fltAggr managed object property")
_CfprPowerGroupIntId_Type = SnmpAdminString
_CfprPowerGroupIntId_Object = MibTableColumn
cfprPowerGroupIntId = _CfprPowerGroupIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 10),
    _CfprPowerGroupIntId_Type()
)
cfprPowerGroupIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupIntId.setDescription("Cisco Firepower power:Group:intId managed object property")
_CfprPowerGroupMinReqPower_Type = Gauge32
_CfprPowerGroupMinReqPower_Object = MibTableColumn
cfprPowerGroupMinReqPower = _CfprPowerGroupMinReqPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 11),
    _CfprPowerGroupMinReqPower_Type()
)
cfprPowerGroupMinReqPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupMinReqPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupMinReqPower.setDescription("Cisco Firepower power:Group:minReqPower managed object property")
_CfprPowerGroupName_Type = SnmpAdminString
_CfprPowerGroupName_Object = MibTableColumn
cfprPowerGroupName = _CfprPowerGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 12),
    _CfprPowerGroupName_Type()
)
cfprPowerGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupName.setDescription("Cisco Firepower power:Group:name managed object property")
_CfprPowerGroupOperCommitted_Type = Gauge32
_CfprPowerGroupOperCommitted_Object = MibTableColumn
cfprPowerGroupOperCommitted = _CfprPowerGroupOperCommitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 13),
    _CfprPowerGroupOperCommitted_Type()
)
cfprPowerGroupOperCommitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupOperCommitted.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupOperCommitted.setDescription("Cisco Firepower power:Group:operCommitted managed object property")
_CfprPowerGroupOperPeak_Type = Gauge32
_CfprPowerGroupOperPeak_Object = MibTableColumn
cfprPowerGroupOperPeak = _CfprPowerGroupOperPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 14),
    _CfprPowerGroupOperPeak_Type()
)
cfprPowerGroupOperPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupOperPeak.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupOperPeak.setDescription("Cisco Firepower power:Group:operPeak managed object property")
_CfprPowerGroupOperState_Type = CfprPowerGroupState
_CfprPowerGroupOperState_Object = MibTableColumn
cfprPowerGroupOperState = _CfprPowerGroupOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 15),
    _CfprPowerGroupOperState_Type()
)
cfprPowerGroupOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupOperState.setDescription("Cisco Firepower power:Group:operState managed object property")
_CfprPowerGroupPolicyLevel_Type = Gauge32
_CfprPowerGroupPolicyLevel_Object = MibTableColumn
cfprPowerGroupPolicyLevel = _CfprPowerGroupPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 16),
    _CfprPowerGroupPolicyLevel_Type()
)
cfprPowerGroupPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupPolicyLevel.setDescription("Cisco Firepower power:Group:policyLevel managed object property")
_CfprPowerGroupPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPowerGroupPolicyOwner_Object = MibTableColumn
cfprPowerGroupPolicyOwner = _CfprPowerGroupPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 17),
    _CfprPowerGroupPolicyOwner_Type()
)
cfprPowerGroupPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupPolicyOwner.setDescription("Cisco Firepower power:Group:policyOwner managed object property")
_CfprPowerGroupQualifier_Type = SnmpAdminString
_CfprPowerGroupQualifier_Object = MibTableColumn
cfprPowerGroupQualifier = _CfprPowerGroupQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 18),
    _CfprPowerGroupQualifier_Type()
)
cfprPowerGroupQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualifier.setDescription("Cisco Firepower power:Group:qualifier managed object property")
_CfprPowerGroupRealloc_Type = CfprPowerReallocation
_CfprPowerGroupRealloc_Object = MibTableColumn
cfprPowerGroupRealloc = _CfprPowerGroupRealloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 4, 1, 19),
    _CfprPowerGroupRealloc_Type()
)
cfprPowerGroupRealloc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupRealloc.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupRealloc.setDescription("Cisco Firepower power:Group:realloc managed object property")
_CfprPowerGroupAdditionPolicyTable_Object = MibTable
cfprPowerGroupAdditionPolicyTable = _CfprPowerGroupAdditionPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5)
)
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyTable.setDescription("Cisco Firepower power:GroupAdditionPolicy managed object table")
_CfprPowerGroupAdditionPolicyEntry_Object = MibTableRow
cfprPowerGroupAdditionPolicyEntry = _CfprPowerGroupAdditionPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1)
)
cfprPowerGroupAdditionPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerGroupAdditionPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyEntry.setDescription("Entry for the cfprPowerGroupAdditionPolicyTable table.")
_CfprPowerGroupAdditionPolicyInstanceId_Type = CfprManagedObjectId
_CfprPowerGroupAdditionPolicyInstanceId_Object = MibTableColumn
cfprPowerGroupAdditionPolicyInstanceId = _CfprPowerGroupAdditionPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 1),
    _CfprPowerGroupAdditionPolicyInstanceId_Type()
)
cfprPowerGroupAdditionPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerGroupAdditionPolicyDn_Type = CfprManagedObjectDn
_CfprPowerGroupAdditionPolicyDn_Object = MibTableColumn
cfprPowerGroupAdditionPolicyDn = _CfprPowerGroupAdditionPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 2),
    _CfprPowerGroupAdditionPolicyDn_Type()
)
cfprPowerGroupAdditionPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyDn.setDescription("Cisco Firepower power:GroupAdditionPolicy:dn managed object property")
_CfprPowerGroupAdditionPolicyRn_Type = SnmpAdminString
_CfprPowerGroupAdditionPolicyRn_Object = MibTableColumn
cfprPowerGroupAdditionPolicyRn = _CfprPowerGroupAdditionPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 3),
    _CfprPowerGroupAdditionPolicyRn_Type()
)
cfprPowerGroupAdditionPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyRn.setDescription("Cisco Firepower power:GroupAdditionPolicy:rn managed object property")
_CfprPowerGroupAdditionPolicyAction_Type = CfprPowerChThrAction
_CfprPowerGroupAdditionPolicyAction_Object = MibTableColumn
cfprPowerGroupAdditionPolicyAction = _CfprPowerGroupAdditionPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 4),
    _CfprPowerGroupAdditionPolicyAction_Type()
)
cfprPowerGroupAdditionPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyAction.setDescription("Cisco Firepower power:GroupAdditionPolicy:action managed object property")
_CfprPowerGroupAdditionPolicyDescr_Type = SnmpAdminString
_CfprPowerGroupAdditionPolicyDescr_Object = MibTableColumn
cfprPowerGroupAdditionPolicyDescr = _CfprPowerGroupAdditionPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 5),
    _CfprPowerGroupAdditionPolicyDescr_Type()
)
cfprPowerGroupAdditionPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyDescr.setDescription("Cisco Firepower power:GroupAdditionPolicy:descr managed object property")
_CfprPowerGroupAdditionPolicyIntId_Type = SnmpAdminString
_CfprPowerGroupAdditionPolicyIntId_Object = MibTableColumn
cfprPowerGroupAdditionPolicyIntId = _CfprPowerGroupAdditionPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 6),
    _CfprPowerGroupAdditionPolicyIntId_Type()
)
cfprPowerGroupAdditionPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyIntId.setDescription("Cisco Firepower power:GroupAdditionPolicy:intId managed object property")
_CfprPowerGroupAdditionPolicyName_Type = SnmpAdminString
_CfprPowerGroupAdditionPolicyName_Object = MibTableColumn
cfprPowerGroupAdditionPolicyName = _CfprPowerGroupAdditionPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 7),
    _CfprPowerGroupAdditionPolicyName_Type()
)
cfprPowerGroupAdditionPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyName.setDescription("Cisco Firepower power:GroupAdditionPolicy:name managed object property")
_CfprPowerGroupAdditionPolicyPolicyLevel_Type = Gauge32
_CfprPowerGroupAdditionPolicyPolicyLevel_Object = MibTableColumn
cfprPowerGroupAdditionPolicyPolicyLevel = _CfprPowerGroupAdditionPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 8),
    _CfprPowerGroupAdditionPolicyPolicyLevel_Type()
)
cfprPowerGroupAdditionPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyPolicyLevel.setDescription("Cisco Firepower power:GroupAdditionPolicy:policyLevel managed object property")
_CfprPowerGroupAdditionPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPowerGroupAdditionPolicyPolicyOwner_Object = MibTableColumn
cfprPowerGroupAdditionPolicyPolicyOwner = _CfprPowerGroupAdditionPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 5, 1, 9),
    _CfprPowerGroupAdditionPolicyPolicyOwner_Type()
)
cfprPowerGroupAdditionPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupAdditionPolicyPolicyOwner.setDescription("Cisco Firepower power:GroupAdditionPolicy:policyOwner managed object property")
_CfprPowerGroupQualTable_Object = MibTable
cfprPowerGroupQualTable = _CfprPowerGroupQualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 6)
)
if mibBuilder.loadTexts:
    cfprPowerGroupQualTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualTable.setDescription("Cisco Firepower power:GroupQual managed object table")
_CfprPowerGroupQualEntry_Object = MibTableRow
cfprPowerGroupQualEntry = _CfprPowerGroupQualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 6, 1)
)
cfprPowerGroupQualEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerGroupQualInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerGroupQualEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualEntry.setDescription("Entry for the cfprPowerGroupQualTable table.")
_CfprPowerGroupQualInstanceId_Type = CfprManagedObjectId
_CfprPowerGroupQualInstanceId_Object = MibTableColumn
cfprPowerGroupQualInstanceId = _CfprPowerGroupQualInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 6, 1, 1),
    _CfprPowerGroupQualInstanceId_Type()
)
cfprPowerGroupQualInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerGroupQualInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerGroupQualDn_Type = CfprManagedObjectDn
_CfprPowerGroupQualDn_Object = MibTableColumn
cfprPowerGroupQualDn = _CfprPowerGroupQualDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 6, 1, 2),
    _CfprPowerGroupQualDn_Type()
)
cfprPowerGroupQualDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupQualDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualDn.setDescription("Cisco Firepower power:GroupQual:dn managed object property")
_CfprPowerGroupQualRn_Type = SnmpAdminString
_CfprPowerGroupQualRn_Object = MibTableColumn
cfprPowerGroupQualRn = _CfprPowerGroupQualRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 6, 1, 3),
    _CfprPowerGroupQualRn_Type()
)
cfprPowerGroupQualRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupQualRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualRn.setDescription("Cisco Firepower power:GroupQual:rn managed object property")
_CfprPowerGroupQualGroupName_Type = SnmpAdminString
_CfprPowerGroupQualGroupName_Object = MibTableColumn
cfprPowerGroupQualGroupName = _CfprPowerGroupQualGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 6, 1, 4),
    _CfprPowerGroupQualGroupName_Type()
)
cfprPowerGroupQualGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupQualGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupQualGroupName.setDescription("Cisco Firepower power:GroupQual:groupName managed object property")
_CfprPowerGroupStatsTable_Object = MibTable
cfprPowerGroupStatsTable = _CfprPowerGroupStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7)
)
if mibBuilder.loadTexts:
    cfprPowerGroupStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsTable.setDescription("Cisco Firepower power:GroupStats managed object table")
_CfprPowerGroupStatsEntry_Object = MibTableRow
cfprPowerGroupStatsEntry = _CfprPowerGroupStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1)
)
cfprPowerGroupStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerGroupStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerGroupStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsEntry.setDescription("Entry for the cfprPowerGroupStatsTable table.")
_CfprPowerGroupStatsInstanceId_Type = CfprManagedObjectId
_CfprPowerGroupStatsInstanceId_Object = MibTableColumn
cfprPowerGroupStatsInstanceId = _CfprPowerGroupStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 1),
    _CfprPowerGroupStatsInstanceId_Type()
)
cfprPowerGroupStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerGroupStatsDn_Type = CfprManagedObjectDn
_CfprPowerGroupStatsDn_Object = MibTableColumn
cfprPowerGroupStatsDn = _CfprPowerGroupStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 2),
    _CfprPowerGroupStatsDn_Type()
)
cfprPowerGroupStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsDn.setDescription("Cisco Firepower power:GroupStats:dn managed object property")
_CfprPowerGroupStatsRn_Type = SnmpAdminString
_CfprPowerGroupStatsRn_Object = MibTableColumn
cfprPowerGroupStatsRn = _CfprPowerGroupStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 3),
    _CfprPowerGroupStatsRn_Type()
)
cfprPowerGroupStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsRn.setDescription("Cisco Firepower power:GroupStats:rn managed object property")
_CfprPowerGroupStatsIntervals_Type = Gauge32
_CfprPowerGroupStatsIntervals_Object = MibTableColumn
cfprPowerGroupStatsIntervals = _CfprPowerGroupStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 4),
    _CfprPowerGroupStatsIntervals_Type()
)
cfprPowerGroupStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsIntervals.setDescription("Cisco Firepower power:GroupStats:intervals managed object property")
_CfprPowerGroupStatsPower_Type = Integer32
_CfprPowerGroupStatsPower_Object = MibTableColumn
cfprPowerGroupStatsPower = _CfprPowerGroupStatsPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 5),
    _CfprPowerGroupStatsPower_Type()
)
cfprPowerGroupStatsPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPower.setDescription("Cisco Firepower power:GroupStats:power managed object property")
_CfprPowerGroupStatsPowerAvg_Type = Integer32
_CfprPowerGroupStatsPowerAvg_Object = MibTableColumn
cfprPowerGroupStatsPowerAvg = _CfprPowerGroupStatsPowerAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 6),
    _CfprPowerGroupStatsPowerAvg_Type()
)
cfprPowerGroupStatsPowerAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPowerAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPowerAvg.setDescription("Cisco Firepower power:GroupStats:powerAvg managed object property")
_CfprPowerGroupStatsPowerMax_Type = Integer32
_CfprPowerGroupStatsPowerMax_Object = MibTableColumn
cfprPowerGroupStatsPowerMax = _CfprPowerGroupStatsPowerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 7),
    _CfprPowerGroupStatsPowerMax_Type()
)
cfprPowerGroupStatsPowerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPowerMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPowerMax.setDescription("Cisco Firepower power:GroupStats:powerMax managed object property")
_CfprPowerGroupStatsPowerMin_Type = Integer32
_CfprPowerGroupStatsPowerMin_Object = MibTableColumn
cfprPowerGroupStatsPowerMin = _CfprPowerGroupStatsPowerMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 8),
    _CfprPowerGroupStatsPowerMin_Type()
)
cfprPowerGroupStatsPowerMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPowerMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsPowerMin.setDescription("Cisco Firepower power:GroupStats:powerMin managed object property")
_CfprPowerGroupStatsSuspect_Type = TruthValue
_CfprPowerGroupStatsSuspect_Object = MibTableColumn
cfprPowerGroupStatsSuspect = _CfprPowerGroupStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 9),
    _CfprPowerGroupStatsSuspect_Type()
)
cfprPowerGroupStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsSuspect.setDescription("Cisco Firepower power:GroupStats:suspect managed object property")
_CfprPowerGroupStatsThresholded_Type = CfprPowerGroupStatsThresholded
_CfprPowerGroupStatsThresholded_Object = MibTableColumn
cfprPowerGroupStatsThresholded = _CfprPowerGroupStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 10),
    _CfprPowerGroupStatsThresholded_Type()
)
cfprPowerGroupStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsThresholded.setDescription("Cisco Firepower power:GroupStats:thresholded managed object property")
_CfprPowerGroupStatsTimeCollected_Type = DateAndTime
_CfprPowerGroupStatsTimeCollected_Object = MibTableColumn
cfprPowerGroupStatsTimeCollected = _CfprPowerGroupStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 11),
    _CfprPowerGroupStatsTimeCollected_Type()
)
cfprPowerGroupStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsTimeCollected.setDescription("Cisco Firepower power:GroupStats:timeCollected managed object property")
_CfprPowerGroupStatsUpdate_Type = Gauge32
_CfprPowerGroupStatsUpdate_Object = MibTableColumn
cfprPowerGroupStatsUpdate = _CfprPowerGroupStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 7, 1, 12),
    _CfprPowerGroupStatsUpdate_Type()
)
cfprPowerGroupStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsUpdate.setDescription("Cisco Firepower power:GroupStats:update managed object property")
_CfprPowerGroupStatsHistTable_Object = MibTable
cfprPowerGroupStatsHistTable = _CfprPowerGroupStatsHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8)
)
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistTable.setDescription("Cisco Firepower power:GroupStatsHist managed object table")
_CfprPowerGroupStatsHistEntry_Object = MibTableRow
cfprPowerGroupStatsHistEntry = _CfprPowerGroupStatsHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1)
)
cfprPowerGroupStatsHistEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerGroupStatsHistInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistEntry.setDescription("Entry for the cfprPowerGroupStatsHistTable table.")
_CfprPowerGroupStatsHistInstanceId_Type = CfprManagedObjectId
_CfprPowerGroupStatsHistInstanceId_Object = MibTableColumn
cfprPowerGroupStatsHistInstanceId = _CfprPowerGroupStatsHistInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 1),
    _CfprPowerGroupStatsHistInstanceId_Type()
)
cfprPowerGroupStatsHistInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerGroupStatsHistDn_Type = CfprManagedObjectDn
_CfprPowerGroupStatsHistDn_Object = MibTableColumn
cfprPowerGroupStatsHistDn = _CfprPowerGroupStatsHistDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 2),
    _CfprPowerGroupStatsHistDn_Type()
)
cfprPowerGroupStatsHistDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistDn.setDescription("Cisco Firepower power:GroupStatsHist:dn managed object property")
_CfprPowerGroupStatsHistRn_Type = SnmpAdminString
_CfprPowerGroupStatsHistRn_Object = MibTableColumn
cfprPowerGroupStatsHistRn = _CfprPowerGroupStatsHistRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 3),
    _CfprPowerGroupStatsHistRn_Type()
)
cfprPowerGroupStatsHistRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistRn.setDescription("Cisco Firepower power:GroupStatsHist:rn managed object property")
_CfprPowerGroupStatsHistId_Type = Unsigned64
_CfprPowerGroupStatsHistId_Object = MibTableColumn
cfprPowerGroupStatsHistId = _CfprPowerGroupStatsHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 4),
    _CfprPowerGroupStatsHistId_Type()
)
cfprPowerGroupStatsHistId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistId.setDescription("Cisco Firepower power:GroupStatsHist:id managed object property")
_CfprPowerGroupStatsHistMostRecent_Type = TruthValue
_CfprPowerGroupStatsHistMostRecent_Object = MibTableColumn
cfprPowerGroupStatsHistMostRecent = _CfprPowerGroupStatsHistMostRecent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 5),
    _CfprPowerGroupStatsHistMostRecent_Type()
)
cfprPowerGroupStatsHistMostRecent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistMostRecent.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistMostRecent.setDescription("Cisco Firepower power:GroupStatsHist:mostRecent managed object property")
_CfprPowerGroupStatsHistPower_Type = Integer32
_CfprPowerGroupStatsHistPower_Object = MibTableColumn
cfprPowerGroupStatsHistPower = _CfprPowerGroupStatsHistPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 6),
    _CfprPowerGroupStatsHistPower_Type()
)
cfprPowerGroupStatsHistPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPower.setDescription("Cisco Firepower power:GroupStatsHist:power managed object property")
_CfprPowerGroupStatsHistPowerAvg_Type = Integer32
_CfprPowerGroupStatsHistPowerAvg_Object = MibTableColumn
cfprPowerGroupStatsHistPowerAvg = _CfprPowerGroupStatsHistPowerAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 7),
    _CfprPowerGroupStatsHistPowerAvg_Type()
)
cfprPowerGroupStatsHistPowerAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPowerAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPowerAvg.setDescription("Cisco Firepower power:GroupStatsHist:powerAvg managed object property")
_CfprPowerGroupStatsHistPowerMax_Type = Integer32
_CfprPowerGroupStatsHistPowerMax_Object = MibTableColumn
cfprPowerGroupStatsHistPowerMax = _CfprPowerGroupStatsHistPowerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 8),
    _CfprPowerGroupStatsHistPowerMax_Type()
)
cfprPowerGroupStatsHistPowerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPowerMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPowerMax.setDescription("Cisco Firepower power:GroupStatsHist:powerMax managed object property")
_CfprPowerGroupStatsHistPowerMin_Type = Integer32
_CfprPowerGroupStatsHistPowerMin_Object = MibTableColumn
cfprPowerGroupStatsHistPowerMin = _CfprPowerGroupStatsHistPowerMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 9),
    _CfprPowerGroupStatsHistPowerMin_Type()
)
cfprPowerGroupStatsHistPowerMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPowerMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistPowerMin.setDescription("Cisco Firepower power:GroupStatsHist:powerMin managed object property")
_CfprPowerGroupStatsHistSuspect_Type = TruthValue
_CfprPowerGroupStatsHistSuspect_Object = MibTableColumn
cfprPowerGroupStatsHistSuspect = _CfprPowerGroupStatsHistSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 10),
    _CfprPowerGroupStatsHistSuspect_Type()
)
cfprPowerGroupStatsHistSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistSuspect.setDescription("Cisco Firepower power:GroupStatsHist:suspect managed object property")
_CfprPowerGroupStatsHistThresholded_Type = CfprPowerGroupStatsHistThresholded
_CfprPowerGroupStatsHistThresholded_Object = MibTableColumn
cfprPowerGroupStatsHistThresholded = _CfprPowerGroupStatsHistThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 11),
    _CfprPowerGroupStatsHistThresholded_Type()
)
cfprPowerGroupStatsHistThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistThresholded.setDescription("Cisco Firepower power:GroupStatsHist:thresholded managed object property")
_CfprPowerGroupStatsHistTimeCollected_Type = DateAndTime
_CfprPowerGroupStatsHistTimeCollected_Object = MibTableColumn
cfprPowerGroupStatsHistTimeCollected = _CfprPowerGroupStatsHistTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 8, 1, 12),
    _CfprPowerGroupStatsHistTimeCollected_Type()
)
cfprPowerGroupStatsHistTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerGroupStatsHistTimeCollected.setDescription("Cisco Firepower power:GroupStatsHist:timeCollected managed object property")
_CfprPowerMgmtPolicyTable_Object = MibTable
cfprPowerMgmtPolicyTable = _CfprPowerMgmtPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9)
)
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyTable.setDescription("Cisco Firepower power:MgmtPolicy managed object table")
_CfprPowerMgmtPolicyEntry_Object = MibTableRow
cfprPowerMgmtPolicyEntry = _CfprPowerMgmtPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1)
)
cfprPowerMgmtPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerMgmtPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyEntry.setDescription("Entry for the cfprPowerMgmtPolicyTable table.")
_CfprPowerMgmtPolicyInstanceId_Type = CfprManagedObjectId
_CfprPowerMgmtPolicyInstanceId_Object = MibTableColumn
cfprPowerMgmtPolicyInstanceId = _CfprPowerMgmtPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 1),
    _CfprPowerMgmtPolicyInstanceId_Type()
)
cfprPowerMgmtPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerMgmtPolicyDn_Type = CfprManagedObjectDn
_CfprPowerMgmtPolicyDn_Object = MibTableColumn
cfprPowerMgmtPolicyDn = _CfprPowerMgmtPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 2),
    _CfprPowerMgmtPolicyDn_Type()
)
cfprPowerMgmtPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyDn.setDescription("Cisco Firepower power:MgmtPolicy:dn managed object property")
_CfprPowerMgmtPolicyRn_Type = SnmpAdminString
_CfprPowerMgmtPolicyRn_Object = MibTableColumn
cfprPowerMgmtPolicyRn = _CfprPowerMgmtPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 3),
    _CfprPowerMgmtPolicyRn_Type()
)
cfprPowerMgmtPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyRn.setDescription("Cisco Firepower power:MgmtPolicy:rn managed object property")
_CfprPowerMgmtPolicyDescr_Type = SnmpAdminString
_CfprPowerMgmtPolicyDescr_Object = MibTableColumn
cfprPowerMgmtPolicyDescr = _CfprPowerMgmtPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 4),
    _CfprPowerMgmtPolicyDescr_Type()
)
cfprPowerMgmtPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyDescr.setDescription("Cisco Firepower power:MgmtPolicy:descr managed object property")
_CfprPowerMgmtPolicyIntId_Type = SnmpAdminString
_CfprPowerMgmtPolicyIntId_Object = MibTableColumn
cfprPowerMgmtPolicyIntId = _CfprPowerMgmtPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 5),
    _CfprPowerMgmtPolicyIntId_Type()
)
cfprPowerMgmtPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyIntId.setDescription("Cisco Firepower power:MgmtPolicy:intId managed object property")
_CfprPowerMgmtPolicyName_Type = SnmpAdminString
_CfprPowerMgmtPolicyName_Object = MibTableColumn
cfprPowerMgmtPolicyName = _CfprPowerMgmtPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 6),
    _CfprPowerMgmtPolicyName_Type()
)
cfprPowerMgmtPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyName.setDescription("Cisco Firepower power:MgmtPolicy:name managed object property")
_CfprPowerMgmtPolicyPolicyLevel_Type = Gauge32
_CfprPowerMgmtPolicyPolicyLevel_Object = MibTableColumn
cfprPowerMgmtPolicyPolicyLevel = _CfprPowerMgmtPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 7),
    _CfprPowerMgmtPolicyPolicyLevel_Type()
)
cfprPowerMgmtPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyPolicyLevel.setDescription("Cisco Firepower power:MgmtPolicy:policyLevel managed object property")
_CfprPowerMgmtPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPowerMgmtPolicyPolicyOwner_Object = MibTableColumn
cfprPowerMgmtPolicyPolicyOwner = _CfprPowerMgmtPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 8),
    _CfprPowerMgmtPolicyPolicyOwner_Type()
)
cfprPowerMgmtPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyPolicyOwner.setDescription("Cisco Firepower power:MgmtPolicy:policyOwner managed object property")
_CfprPowerMgmtPolicyProfiling_Type = TruthValue
_CfprPowerMgmtPolicyProfiling_Object = MibTableColumn
cfprPowerMgmtPolicyProfiling = _CfprPowerMgmtPolicyProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 9),
    _CfprPowerMgmtPolicyProfiling_Type()
)
cfprPowerMgmtPolicyProfiling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyProfiling.setDescription("Cisco Firepower power:MgmtPolicy:profiling managed object property")
_CfprPowerMgmtPolicyStyle_Type = CfprPowerMgmtStyle
_CfprPowerMgmtPolicyStyle_Object = MibTableColumn
cfprPowerMgmtPolicyStyle = _CfprPowerMgmtPolicyStyle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 9, 1, 10),
    _CfprPowerMgmtPolicyStyle_Type()
)
cfprPowerMgmtPolicyStyle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyStyle.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerMgmtPolicyStyle.setDescription("Cisco Firepower power:MgmtPolicy:style managed object property")
_CfprPowerPlacementTable_Object = MibTable
cfprPowerPlacementTable = _CfprPowerPlacementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10)
)
if mibBuilder.loadTexts:
    cfprPowerPlacementTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementTable.setDescription("Cisco Firepower power:Placement managed object table")
_CfprPowerPlacementEntry_Object = MibTableRow
cfprPowerPlacementEntry = _CfprPowerPlacementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1)
)
cfprPowerPlacementEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerPlacementInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerPlacementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementEntry.setDescription("Entry for the cfprPowerPlacementTable table.")
_CfprPowerPlacementInstanceId_Type = CfprManagedObjectId
_CfprPowerPlacementInstanceId_Object = MibTableColumn
cfprPowerPlacementInstanceId = _CfprPowerPlacementInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 1),
    _CfprPowerPlacementInstanceId_Type()
)
cfprPowerPlacementInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerPlacementInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerPlacementDn_Type = CfprManagedObjectDn
_CfprPowerPlacementDn_Object = MibTableColumn
cfprPowerPlacementDn = _CfprPowerPlacementDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 2),
    _CfprPowerPlacementDn_Type()
)
cfprPowerPlacementDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementDn.setDescription("Cisco Firepower power:Placement:dn managed object property")
_CfprPowerPlacementRn_Type = SnmpAdminString
_CfprPowerPlacementRn_Object = MibTableColumn
cfprPowerPlacementRn = _CfprPowerPlacementRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 3),
    _CfprPowerPlacementRn_Type()
)
cfprPowerPlacementRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementRn.setDescription("Cisco Firepower power:Placement:rn managed object property")
_CfprPowerPlacementDescr_Type = SnmpAdminString
_CfprPowerPlacementDescr_Object = MibTableColumn
cfprPowerPlacementDescr = _CfprPowerPlacementDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 4),
    _CfprPowerPlacementDescr_Type()
)
cfprPowerPlacementDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementDescr.setDescription("Cisco Firepower power:Placement:descr managed object property")
_CfprPowerPlacementIntId_Type = SnmpAdminString
_CfprPowerPlacementIntId_Object = MibTableColumn
cfprPowerPlacementIntId = _CfprPowerPlacementIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 5),
    _CfprPowerPlacementIntId_Type()
)
cfprPowerPlacementIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementIntId.setDescription("Cisco Firepower power:Placement:intId managed object property")
_CfprPowerPlacementName_Type = SnmpAdminString
_CfprPowerPlacementName_Object = MibTableColumn
cfprPowerPlacementName = _CfprPowerPlacementName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 6),
    _CfprPowerPlacementName_Type()
)
cfprPowerPlacementName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementName.setDescription("Cisco Firepower power:Placement:name managed object property")
_CfprPowerPlacementPeerReqConflict_Type = CfprPowerReqConflict
_CfprPowerPlacementPeerReqConflict_Object = MibTableColumn
cfprPowerPlacementPeerReqConflict = _CfprPowerPlacementPeerReqConflict_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 7),
    _CfprPowerPlacementPeerReqConflict_Type()
)
cfprPowerPlacementPeerReqConflict.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementPeerReqConflict.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementPeerReqConflict.setDescription("Cisco Firepower power:Placement:peerReqConflict managed object property")
_CfprPowerPlacementPgName_Type = SnmpAdminString
_CfprPowerPlacementPgName_Object = MibTableColumn
cfprPowerPlacementPgName = _CfprPowerPlacementPgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 8),
    _CfprPowerPlacementPgName_Type()
)
cfprPowerPlacementPgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementPgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementPgName.setDescription("Cisco Firepower power:Placement:pgName managed object property")
_CfprPowerPlacementPolicyLevel_Type = Gauge32
_CfprPowerPlacementPolicyLevel_Object = MibTableColumn
cfprPowerPlacementPolicyLevel = _CfprPowerPlacementPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 9),
    _CfprPowerPlacementPolicyLevel_Type()
)
cfprPowerPlacementPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementPolicyLevel.setDescription("Cisco Firepower power:Placement:policyLevel managed object property")
_CfprPowerPlacementPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPowerPlacementPolicyOwner_Object = MibTableColumn
cfprPowerPlacementPolicyOwner = _CfprPowerPlacementPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 10),
    _CfprPowerPlacementPolicyOwner_Type()
)
cfprPowerPlacementPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementPolicyOwner.setDescription("Cisco Firepower power:Placement:policyOwner managed object property")
_CfprPowerPlacementPrioShare_Type = CfprPowerPrioritySharing
_CfprPowerPlacementPrioShare_Object = MibTableColumn
cfprPowerPlacementPrioShare = _CfprPowerPlacementPrioShare_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 11),
    _CfprPowerPlacementPrioShare_Type()
)
cfprPowerPlacementPrioShare.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementPrioShare.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementPrioShare.setDescription("Cisco Firepower power:Placement:prioShare managed object property")
_CfprPowerPlacementSelfReqConflict_Type = CfprPowerReqConflict
_CfprPowerPlacementSelfReqConflict_Object = MibTableColumn
cfprPowerPlacementSelfReqConflict = _CfprPowerPlacementSelfReqConflict_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 10, 1, 12),
    _CfprPowerPlacementSelfReqConflict_Type()
)
cfprPowerPlacementSelfReqConflict.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPlacementSelfReqConflict.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPlacementSelfReqConflict.setDescription("Cisco Firepower power:Placement:selfReqConflict managed object property")
_CfprPowerPolicyTable_Object = MibTable
cfprPowerPolicyTable = _CfprPowerPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11)
)
if mibBuilder.loadTexts:
    cfprPowerPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyTable.setDescription("Cisco Firepower power:Policy managed object table")
_CfprPowerPolicyEntry_Object = MibTableRow
cfprPowerPolicyEntry = _CfprPowerPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1)
)
cfprPowerPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyEntry.setDescription("Entry for the cfprPowerPolicyTable table.")
_CfprPowerPolicyInstanceId_Type = CfprManagedObjectId
_CfprPowerPolicyInstanceId_Object = MibTableColumn
cfprPowerPolicyInstanceId = _CfprPowerPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 1),
    _CfprPowerPolicyInstanceId_Type()
)
cfprPowerPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerPolicyDn_Type = CfprManagedObjectDn
_CfprPowerPolicyDn_Object = MibTableColumn
cfprPowerPolicyDn = _CfprPowerPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 2),
    _CfprPowerPolicyDn_Type()
)
cfprPowerPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyDn.setDescription("Cisco Firepower power:Policy:dn managed object property")
_CfprPowerPolicyRn_Type = SnmpAdminString
_CfprPowerPolicyRn_Object = MibTableColumn
cfprPowerPolicyRn = _CfprPowerPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 3),
    _CfprPowerPolicyRn_Type()
)
cfprPowerPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyRn.setDescription("Cisco Firepower power:Policy:rn managed object property")
_CfprPowerPolicyDescr_Type = SnmpAdminString
_CfprPowerPolicyDescr_Object = MibTableColumn
cfprPowerPolicyDescr = _CfprPowerPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 4),
    _CfprPowerPolicyDescr_Type()
)
cfprPowerPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyDescr.setDescription("Cisco Firepower power:Policy:descr managed object property")
_CfprPowerPolicyIntId_Type = SnmpAdminString
_CfprPowerPolicyIntId_Object = MibTableColumn
cfprPowerPolicyIntId = _CfprPowerPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 5),
    _CfprPowerPolicyIntId_Type()
)
cfprPowerPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyIntId.setDescription("Cisco Firepower power:Policy:intId managed object property")
_CfprPowerPolicyName_Type = SnmpAdminString
_CfprPowerPolicyName_Object = MibTableColumn
cfprPowerPolicyName = _CfprPowerPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 6),
    _CfprPowerPolicyName_Type()
)
cfprPowerPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyName.setDescription("Cisco Firepower power:Policy:name managed object property")
_CfprPowerPolicyOperPrio_Type = Gauge32
_CfprPowerPolicyOperPrio_Object = MibTableColumn
cfprPowerPolicyOperPrio = _CfprPowerPolicyOperPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 7),
    _CfprPowerPolicyOperPrio_Type()
)
cfprPowerPolicyOperPrio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyOperPrio.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyOperPrio.setDescription("Cisco Firepower power:Policy:operPrio managed object property")
_CfprPowerPolicyPolicyLevel_Type = Gauge32
_CfprPowerPolicyPolicyLevel_Object = MibTableColumn
cfprPowerPolicyPolicyLevel = _CfprPowerPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 8),
    _CfprPowerPolicyPolicyLevel_Type()
)
cfprPowerPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyPolicyLevel.setDescription("Cisco Firepower power:Policy:policyLevel managed object property")
_CfprPowerPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPowerPolicyPolicyOwner_Object = MibTableColumn
cfprPowerPolicyPolicyOwner = _CfprPowerPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 9),
    _CfprPowerPolicyPolicyOwner_Type()
)
cfprPowerPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyPolicyOwner.setDescription("Cisco Firepower power:Policy:policyOwner managed object property")
_CfprPowerPolicyPrio_Type = Gauge32
_CfprPowerPolicyPrio_Object = MibTableColumn
cfprPowerPolicyPrio = _CfprPowerPolicyPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 11, 1, 10),
    _CfprPowerPolicyPrio_Type()
)
cfprPowerPolicyPrio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPolicyPrio.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPolicyPrio.setDescription("Cisco Firepower power:Policy:prio managed object property")
_CfprPowerPrioWghtTable_Object = MibTable
cfprPowerPrioWghtTable = _CfprPowerPrioWghtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12)
)
if mibBuilder.loadTexts:
    cfprPowerPrioWghtTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtTable.setDescription("Cisco Firepower power:PrioWght managed object table")
_CfprPowerPrioWghtEntry_Object = MibTableRow
cfprPowerPrioWghtEntry = _CfprPowerPrioWghtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12, 1)
)
cfprPowerPrioWghtEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerPrioWghtInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerPrioWghtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtEntry.setDescription("Entry for the cfprPowerPrioWghtTable table.")
_CfprPowerPrioWghtInstanceId_Type = CfprManagedObjectId
_CfprPowerPrioWghtInstanceId_Object = MibTableColumn
cfprPowerPrioWghtInstanceId = _CfprPowerPrioWghtInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12, 1, 1),
    _CfprPowerPrioWghtInstanceId_Type()
)
cfprPowerPrioWghtInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerPrioWghtDn_Type = CfprManagedObjectDn
_CfprPowerPrioWghtDn_Object = MibTableColumn
cfprPowerPrioWghtDn = _CfprPowerPrioWghtDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12, 1, 2),
    _CfprPowerPrioWghtDn_Type()
)
cfprPowerPrioWghtDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtDn.setDescription("Cisco Firepower power:PrioWght:dn managed object property")
_CfprPowerPrioWghtRn_Type = SnmpAdminString
_CfprPowerPrioWghtRn_Object = MibTableColumn
cfprPowerPrioWghtRn = _CfprPowerPrioWghtRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12, 1, 3),
    _CfprPowerPrioWghtRn_Type()
)
cfprPowerPrioWghtRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtRn.setDescription("Cisco Firepower power:PrioWght:rn managed object property")
_CfprPowerPrioWghtPrio_Type = Gauge32
_CfprPowerPrioWghtPrio_Object = MibTableColumn
cfprPowerPrioWghtPrio = _CfprPowerPrioWghtPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12, 1, 4),
    _CfprPowerPrioWghtPrio_Type()
)
cfprPowerPrioWghtPrio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtPrio.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtPrio.setDescription("Cisco Firepower power:PrioWght:prio managed object property")
_CfprPowerPrioWghtWeight_Type = Gauge32
_CfprPowerPrioWghtWeight_Object = MibTableColumn
cfprPowerPrioWghtWeight = _CfprPowerPrioWghtWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 12, 1, 5),
    _CfprPowerPrioWghtWeight_Type()
)
cfprPowerPrioWghtWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtWeight.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerPrioWghtWeight.setDescription("Cisco Firepower power:PrioWght:weight managed object property")
_CfprPowerProfiledPowerTable_Object = MibTable
cfprPowerProfiledPowerTable = _CfprPowerProfiledPowerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13)
)
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerTable.setDescription("Cisco Firepower power:ProfiledPower managed object table")
_CfprPowerProfiledPowerEntry_Object = MibTableRow
cfprPowerProfiledPowerEntry = _CfprPowerProfiledPowerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1)
)
cfprPowerProfiledPowerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerProfiledPowerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerEntry.setDescription("Entry for the cfprPowerProfiledPowerTable table.")
_CfprPowerProfiledPowerInstanceId_Type = CfprManagedObjectId
_CfprPowerProfiledPowerInstanceId_Object = MibTableColumn
cfprPowerProfiledPowerInstanceId = _CfprPowerProfiledPowerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 1),
    _CfprPowerProfiledPowerInstanceId_Type()
)
cfprPowerProfiledPowerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerProfiledPowerDn_Type = CfprManagedObjectDn
_CfprPowerProfiledPowerDn_Object = MibTableColumn
cfprPowerProfiledPowerDn = _CfprPowerProfiledPowerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 2),
    _CfprPowerProfiledPowerDn_Type()
)
cfprPowerProfiledPowerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerDn.setDescription("Cisco Firepower power:ProfiledPower:dn managed object property")
_CfprPowerProfiledPowerRn_Type = SnmpAdminString
_CfprPowerProfiledPowerRn_Object = MibTableColumn
cfprPowerProfiledPowerRn = _CfprPowerProfiledPowerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 3),
    _CfprPowerProfiledPowerRn_Type()
)
cfprPowerProfiledPowerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerRn.setDescription("Cisco Firepower power:ProfiledPower:rn managed object property")
_CfprPowerProfiledPowerAbsMinPostPower_Type = Gauge32
_CfprPowerProfiledPowerAbsMinPostPower_Object = MibTableColumn
cfprPowerProfiledPowerAbsMinPostPower = _CfprPowerProfiledPowerAbsMinPostPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 4),
    _CfprPowerProfiledPowerAbsMinPostPower_Type()
)
cfprPowerProfiledPowerAbsMinPostPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerAbsMinPostPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerAbsMinPostPower.setDescription("Cisco Firepower power:ProfiledPower:absMinPostPower managed object property")
_CfprPowerProfiledPowerMaxAppPower_Type = Gauge32
_CfprPowerProfiledPowerMaxAppPower_Object = MibTableColumn
cfprPowerProfiledPowerMaxAppPower = _CfprPowerProfiledPowerMaxAppPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 5),
    _CfprPowerProfiledPowerMaxAppPower_Type()
)
cfprPowerProfiledPowerMaxAppPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMaxAppPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMaxAppPower.setDescription("Cisco Firepower power:ProfiledPower:maxAppPower managed object property")
_CfprPowerProfiledPowerMaxPostPower_Type = Gauge32
_CfprPowerProfiledPowerMaxPostPower_Object = MibTableColumn
cfprPowerProfiledPowerMaxPostPower = _CfprPowerProfiledPowerMaxPostPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 6),
    _CfprPowerProfiledPowerMaxPostPower_Type()
)
cfprPowerProfiledPowerMaxPostPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMaxPostPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMaxPostPower.setDescription("Cisco Firepower power:ProfiledPower:maxPostPower managed object property")
_CfprPowerProfiledPowerMinAppPower_Type = Gauge32
_CfprPowerProfiledPowerMinAppPower_Object = MibTableColumn
cfprPowerProfiledPowerMinAppPower = _CfprPowerProfiledPowerMinAppPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 7),
    _CfprPowerProfiledPowerMinAppPower_Type()
)
cfprPowerProfiledPowerMinAppPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMinAppPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMinAppPower.setDescription("Cisco Firepower power:ProfiledPower:minAppPower managed object property")
_CfprPowerProfiledPowerMinNormPostPower_Type = Gauge32
_CfprPowerProfiledPowerMinNormPostPower_Object = MibTableColumn
cfprPowerProfiledPowerMinNormPostPower = _CfprPowerProfiledPowerMinNormPostPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 8),
    _CfprPowerProfiledPowerMinNormPostPower_Type()
)
cfprPowerProfiledPowerMinNormPostPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMinNormPostPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMinNormPostPower.setDescription("Cisco Firepower power:ProfiledPower:minNormPostPower managed object property")
_CfprPowerProfiledPowerMinPostPower_Type = Gauge32
_CfprPowerProfiledPowerMinPostPower_Object = MibTableColumn
cfprPowerProfiledPowerMinPostPower = _CfprPowerProfiledPowerMinPostPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 9),
    _CfprPowerProfiledPowerMinPostPower_Type()
)
cfprPowerProfiledPowerMinPostPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMinPostPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerMinPostPower.setDescription("Cisco Firepower power:ProfiledPower:minPostPower managed object property")
_CfprPowerProfiledPowerPreDiscoveryPower_Type = Gauge32
_CfprPowerProfiledPowerPreDiscoveryPower_Object = MibTableColumn
cfprPowerProfiledPowerPreDiscoveryPower = _CfprPowerProfiledPowerPreDiscoveryPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 10),
    _CfprPowerProfiledPowerPreDiscoveryPower_Type()
)
cfprPowerProfiledPowerPreDiscoveryPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerPreDiscoveryPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerPreDiscoveryPower.setDescription("Cisco Firepower power:ProfiledPower:preDiscoveryPower managed object property")
_CfprPowerProfiledPowerProfileRunTime_Type = Gauge32
_CfprPowerProfiledPowerProfileRunTime_Object = MibTableColumn
cfprPowerProfiledPowerProfileRunTime = _CfprPowerProfiledPowerProfileRunTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 11),
    _CfprPowerProfiledPowerProfileRunTime_Type()
)
cfprPowerProfiledPowerProfileRunTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfileRunTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfileRunTime.setDescription("Cisco Firepower power:ProfiledPower:profileRunTime managed object property")
_CfprPowerProfiledPowerProfiledBoot_Type = Gauge32
_CfprPowerProfiledPowerProfiledBoot_Object = MibTableColumn
cfprPowerProfiledPowerProfiledBoot = _CfprPowerProfiledPowerProfiledBoot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 12),
    _CfprPowerProfiledPowerProfiledBoot_Type()
)
cfprPowerProfiledPowerProfiledBoot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfiledBoot.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfiledBoot.setDescription("Cisco Firepower power:ProfiledPower:profiledBoot managed object property")
_CfprPowerProfiledPowerProfiledMax_Type = Gauge32
_CfprPowerProfiledPowerProfiledMax_Object = MibTableColumn
cfprPowerProfiledPowerProfiledMax = _CfprPowerProfiledPowerProfiledMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 13),
    _CfprPowerProfiledPowerProfiledMax_Type()
)
cfprPowerProfiledPowerProfiledMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfiledMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfiledMax.setDescription("Cisco Firepower power:ProfiledPower:profiledMax managed object property")
_CfprPowerProfiledPowerProfiledMin_Type = Gauge32
_CfprPowerProfiledPowerProfiledMin_Object = MibTableColumn
cfprPowerProfiledPowerProfiledMin = _CfprPowerProfiledPowerProfiledMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 14),
    _CfprPowerProfiledPowerProfiledMin_Type()
)
cfprPowerProfiledPowerProfiledMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfiledMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerProfiledMin.setDescription("Cisco Firepower power:ProfiledPower:profiledMin managed object property")
_CfprPowerProfiledPowerSkipProfiling_Type = TruthValue
_CfprPowerProfiledPowerSkipProfiling_Object = MibTableColumn
cfprPowerProfiledPowerSkipProfiling = _CfprPowerProfiledPowerSkipProfiling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 13, 1, 15),
    _CfprPowerProfiledPowerSkipProfiling_Type()
)
cfprPowerProfiledPowerSkipProfiling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerSkipProfiling.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerProfiledPowerSkipProfiling.setDescription("Cisco Firepower power:ProfiledPower:skipProfiling managed object property")
_CfprPowerRackUnitMemberTable_Object = MibTable
cfprPowerRackUnitMemberTable = _CfprPowerRackUnitMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14)
)
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberTable.setDescription("Cisco Firepower power:RackUnitMember managed object table")
_CfprPowerRackUnitMemberEntry_Object = MibTableRow
cfprPowerRackUnitMemberEntry = _CfprPowerRackUnitMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14, 1)
)
cfprPowerRackUnitMemberEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-POWER-MIB", "cfprPowerRackUnitMemberInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberEntry.setDescription("Entry for the cfprPowerRackUnitMemberTable table.")
_CfprPowerRackUnitMemberInstanceId_Type = CfprManagedObjectId
_CfprPowerRackUnitMemberInstanceId_Object = MibTableColumn
cfprPowerRackUnitMemberInstanceId = _CfprPowerRackUnitMemberInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14, 1, 1),
    _CfprPowerRackUnitMemberInstanceId_Type()
)
cfprPowerRackUnitMemberInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPowerRackUnitMemberDn_Type = CfprManagedObjectDn
_CfprPowerRackUnitMemberDn_Object = MibTableColumn
cfprPowerRackUnitMemberDn = _CfprPowerRackUnitMemberDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14, 1, 2),
    _CfprPowerRackUnitMemberDn_Type()
)
cfprPowerRackUnitMemberDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberDn.setDescription("Cisco Firepower power:RackUnitMember:dn managed object property")
_CfprPowerRackUnitMemberRn_Type = SnmpAdminString
_CfprPowerRackUnitMemberRn_Object = MibTableColumn
cfprPowerRackUnitMemberRn = _CfprPowerRackUnitMemberRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14, 1, 3),
    _CfprPowerRackUnitMemberRn_Type()
)
cfprPowerRackUnitMemberRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberRn.setDescription("Cisco Firepower power:RackUnitMember:rn managed object property")
_CfprPowerRackUnitMemberId_Type = Gauge32
_CfprPowerRackUnitMemberId_Object = MibTableColumn
cfprPowerRackUnitMemberId = _CfprPowerRackUnitMemberId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14, 1, 4),
    _CfprPowerRackUnitMemberId_Type()
)
cfprPowerRackUnitMemberId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberId.setDescription("Cisco Firepower power:RackUnitMember:id managed object property")
_CfprPowerRackUnitMemberOperState_Type = CfprPowerMemberState
_CfprPowerRackUnitMemberOperState_Object = MibTableColumn
cfprPowerRackUnitMemberOperState = _CfprPowerRackUnitMemberOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 64, 14, 1, 5),
    _CfprPowerRackUnitMemberOperState_Type()
)
cfprPowerRackUnitMemberOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPowerRackUnitMemberOperState.setDescription("Cisco Firepower power:RackUnitMember:operState managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-POWER-MIB",
    **{"cfprPowerObjects": cfprPowerObjects,
       "cfprPowerBudgetTable": cfprPowerBudgetTable,
       "cfprPowerBudgetEntry": cfprPowerBudgetEntry,
       "cfprPowerBudgetInstanceId": cfprPowerBudgetInstanceId,
       "cfprPowerBudgetDn": cfprPowerBudgetDn,
       "cfprPowerBudgetRn": cfprPowerBudgetRn,
       "cfprPowerBudgetAdminCommitted": cfprPowerBudgetAdminCommitted,
       "cfprPowerBudgetAdminFPLockState": cfprPowerBudgetAdminFPLockState,
       "cfprPowerBudgetAdminPeak": cfprPowerBudgetAdminPeak,
       "cfprPowerBudgetAdminPeakNew": cfprPowerBudgetAdminPeakNew,
       "cfprPowerBudgetBootPower": cfprPowerBudgetBootPower,
       "cfprPowerBudgetCapAction": cfprPowerBudgetCapAction,
       "cfprPowerBudgetCatalogPower": cfprPowerBudgetCatalogPower,
       "cfprPowerBudgetChRsrvdPower": cfprPowerBudgetChRsrvdPower,
       "cfprPowerBudgetCurrentPower": cfprPowerBudgetCurrentPower,
       "cfprPowerBudgetDynRealloc": cfprPowerBudgetDynRealloc,
       "cfprPowerBudgetGroupName": cfprPowerBudgetGroupName,
       "cfprPowerBudgetIdlePower": cfprPowerBudgetIdlePower,
       "cfprPowerBudgetMaxPower": cfprPowerBudgetMaxPower,
       "cfprPowerBudgetMinPower": cfprPowerBudgetMinPower,
       "cfprPowerBudgetOperCommitted": cfprPowerBudgetOperCommitted,
       "cfprPowerBudgetOperFPLockState": cfprPowerBudgetOperFPLockState,
       "cfprPowerBudgetOperMin": cfprPowerBudgetOperMin,
       "cfprPowerBudgetOperPeak": cfprPowerBudgetOperPeak,
       "cfprPowerBudgetOperProfMethod": cfprPowerBudgetOperProfMethod,
       "cfprPowerBudgetOperState": cfprPowerBudgetOperState,
       "cfprPowerBudgetPrio": cfprPowerBudgetPrio,
       "cfprPowerBudgetProfMethod": cfprPowerBudgetProfMethod,
       "cfprPowerBudgetProfiling": cfprPowerBudgetProfiling,
       "cfprPowerBudgetPsuCapacity": cfprPowerBudgetPsuCapacity,
       "cfprPowerBudgetPsuLineMode": cfprPowerBudgetPsuLineMode,
       "cfprPowerBudgetPsuState": cfprPowerBudgetPsuState,
       "cfprPowerBudgetScaledWt": cfprPowerBudgetScaledWt,
       "cfprPowerBudgetStyle": cfprPowerBudgetStyle,
       "cfprPowerBudgetUpdateTime": cfprPowerBudgetUpdateTime,
       "cfprPowerBudgetWeight": cfprPowerBudgetWeight,
       "cfprPowerChassisMemberTable": cfprPowerChassisMemberTable,
       "cfprPowerChassisMemberEntry": cfprPowerChassisMemberEntry,
       "cfprPowerChassisMemberInstanceId": cfprPowerChassisMemberInstanceId,
       "cfprPowerChassisMemberDn": cfprPowerChassisMemberDn,
       "cfprPowerChassisMemberRn": cfprPowerChassisMemberRn,
       "cfprPowerChassisMemberId": cfprPowerChassisMemberId,
       "cfprPowerChassisMemberOperState": cfprPowerChassisMemberOperState,
       "cfprPowerEpTable": cfprPowerEpTable,
       "cfprPowerEpEntry": cfprPowerEpEntry,
       "cfprPowerEpInstanceId": cfprPowerEpInstanceId,
       "cfprPowerEpDn": cfprPowerEpDn,
       "cfprPowerEpRn": cfprPowerEpRn,
       "cfprPowerGroupTable": cfprPowerGroupTable,
       "cfprPowerGroupEntry": cfprPowerGroupEntry,
       "cfprPowerGroupInstanceId": cfprPowerGroupInstanceId,
       "cfprPowerGroupDn": cfprPowerGroupDn,
       "cfprPowerGroupRn": cfprPowerGroupRn,
       "cfprPowerGroupAdminCommitted": cfprPowerGroupAdminCommitted,
       "cfprPowerGroupAdminPeak": cfprPowerGroupAdminPeak,
       "cfprPowerGroupCurReqPower": cfprPowerGroupCurReqPower,
       "cfprPowerGroupCurrentPower": cfprPowerGroupCurrentPower,
       "cfprPowerGroupDescr": cfprPowerGroupDescr,
       "cfprPowerGroupFltAggr": cfprPowerGroupFltAggr,
       "cfprPowerGroupIntId": cfprPowerGroupIntId,
       "cfprPowerGroupMinReqPower": cfprPowerGroupMinReqPower,
       "cfprPowerGroupName": cfprPowerGroupName,
       "cfprPowerGroupOperCommitted": cfprPowerGroupOperCommitted,
       "cfprPowerGroupOperPeak": cfprPowerGroupOperPeak,
       "cfprPowerGroupOperState": cfprPowerGroupOperState,
       "cfprPowerGroupPolicyLevel": cfprPowerGroupPolicyLevel,
       "cfprPowerGroupPolicyOwner": cfprPowerGroupPolicyOwner,
       "cfprPowerGroupQualifier": cfprPowerGroupQualifier,
       "cfprPowerGroupRealloc": cfprPowerGroupRealloc,
       "cfprPowerGroupAdditionPolicyTable": cfprPowerGroupAdditionPolicyTable,
       "cfprPowerGroupAdditionPolicyEntry": cfprPowerGroupAdditionPolicyEntry,
       "cfprPowerGroupAdditionPolicyInstanceId": cfprPowerGroupAdditionPolicyInstanceId,
       "cfprPowerGroupAdditionPolicyDn": cfprPowerGroupAdditionPolicyDn,
       "cfprPowerGroupAdditionPolicyRn": cfprPowerGroupAdditionPolicyRn,
       "cfprPowerGroupAdditionPolicyAction": cfprPowerGroupAdditionPolicyAction,
       "cfprPowerGroupAdditionPolicyDescr": cfprPowerGroupAdditionPolicyDescr,
       "cfprPowerGroupAdditionPolicyIntId": cfprPowerGroupAdditionPolicyIntId,
       "cfprPowerGroupAdditionPolicyName": cfprPowerGroupAdditionPolicyName,
       "cfprPowerGroupAdditionPolicyPolicyLevel": cfprPowerGroupAdditionPolicyPolicyLevel,
       "cfprPowerGroupAdditionPolicyPolicyOwner": cfprPowerGroupAdditionPolicyPolicyOwner,
       "cfprPowerGroupQualTable": cfprPowerGroupQualTable,
       "cfprPowerGroupQualEntry": cfprPowerGroupQualEntry,
       "cfprPowerGroupQualInstanceId": cfprPowerGroupQualInstanceId,
       "cfprPowerGroupQualDn": cfprPowerGroupQualDn,
       "cfprPowerGroupQualRn": cfprPowerGroupQualRn,
       "cfprPowerGroupQualGroupName": cfprPowerGroupQualGroupName,
       "cfprPowerGroupStatsTable": cfprPowerGroupStatsTable,
       "cfprPowerGroupStatsEntry": cfprPowerGroupStatsEntry,
       "cfprPowerGroupStatsInstanceId": cfprPowerGroupStatsInstanceId,
       "cfprPowerGroupStatsDn": cfprPowerGroupStatsDn,
       "cfprPowerGroupStatsRn": cfprPowerGroupStatsRn,
       "cfprPowerGroupStatsIntervals": cfprPowerGroupStatsIntervals,
       "cfprPowerGroupStatsPower": cfprPowerGroupStatsPower,
       "cfprPowerGroupStatsPowerAvg": cfprPowerGroupStatsPowerAvg,
       "cfprPowerGroupStatsPowerMax": cfprPowerGroupStatsPowerMax,
       "cfprPowerGroupStatsPowerMin": cfprPowerGroupStatsPowerMin,
       "cfprPowerGroupStatsSuspect": cfprPowerGroupStatsSuspect,
       "cfprPowerGroupStatsThresholded": cfprPowerGroupStatsThresholded,
       "cfprPowerGroupStatsTimeCollected": cfprPowerGroupStatsTimeCollected,
       "cfprPowerGroupStatsUpdate": cfprPowerGroupStatsUpdate,
       "cfprPowerGroupStatsHistTable": cfprPowerGroupStatsHistTable,
       "cfprPowerGroupStatsHistEntry": cfprPowerGroupStatsHistEntry,
       "cfprPowerGroupStatsHistInstanceId": cfprPowerGroupStatsHistInstanceId,
       "cfprPowerGroupStatsHistDn": cfprPowerGroupStatsHistDn,
       "cfprPowerGroupStatsHistRn": cfprPowerGroupStatsHistRn,
       "cfprPowerGroupStatsHistId": cfprPowerGroupStatsHistId,
       "cfprPowerGroupStatsHistMostRecent": cfprPowerGroupStatsHistMostRecent,
       "cfprPowerGroupStatsHistPower": cfprPowerGroupStatsHistPower,
       "cfprPowerGroupStatsHistPowerAvg": cfprPowerGroupStatsHistPowerAvg,
       "cfprPowerGroupStatsHistPowerMax": cfprPowerGroupStatsHistPowerMax,
       "cfprPowerGroupStatsHistPowerMin": cfprPowerGroupStatsHistPowerMin,
       "cfprPowerGroupStatsHistSuspect": cfprPowerGroupStatsHistSuspect,
       "cfprPowerGroupStatsHistThresholded": cfprPowerGroupStatsHistThresholded,
       "cfprPowerGroupStatsHistTimeCollected": cfprPowerGroupStatsHistTimeCollected,
       "cfprPowerMgmtPolicyTable": cfprPowerMgmtPolicyTable,
       "cfprPowerMgmtPolicyEntry": cfprPowerMgmtPolicyEntry,
       "cfprPowerMgmtPolicyInstanceId": cfprPowerMgmtPolicyInstanceId,
       "cfprPowerMgmtPolicyDn": cfprPowerMgmtPolicyDn,
       "cfprPowerMgmtPolicyRn": cfprPowerMgmtPolicyRn,
       "cfprPowerMgmtPolicyDescr": cfprPowerMgmtPolicyDescr,
       "cfprPowerMgmtPolicyIntId": cfprPowerMgmtPolicyIntId,
       "cfprPowerMgmtPolicyName": cfprPowerMgmtPolicyName,
       "cfprPowerMgmtPolicyPolicyLevel": cfprPowerMgmtPolicyPolicyLevel,
       "cfprPowerMgmtPolicyPolicyOwner": cfprPowerMgmtPolicyPolicyOwner,
       "cfprPowerMgmtPolicyProfiling": cfprPowerMgmtPolicyProfiling,
       "cfprPowerMgmtPolicyStyle": cfprPowerMgmtPolicyStyle,
       "cfprPowerPlacementTable": cfprPowerPlacementTable,
       "cfprPowerPlacementEntry": cfprPowerPlacementEntry,
       "cfprPowerPlacementInstanceId": cfprPowerPlacementInstanceId,
       "cfprPowerPlacementDn": cfprPowerPlacementDn,
       "cfprPowerPlacementRn": cfprPowerPlacementRn,
       "cfprPowerPlacementDescr": cfprPowerPlacementDescr,
       "cfprPowerPlacementIntId": cfprPowerPlacementIntId,
       "cfprPowerPlacementName": cfprPowerPlacementName,
       "cfprPowerPlacementPeerReqConflict": cfprPowerPlacementPeerReqConflict,
       "cfprPowerPlacementPgName": cfprPowerPlacementPgName,
       "cfprPowerPlacementPolicyLevel": cfprPowerPlacementPolicyLevel,
       "cfprPowerPlacementPolicyOwner": cfprPowerPlacementPolicyOwner,
       "cfprPowerPlacementPrioShare": cfprPowerPlacementPrioShare,
       "cfprPowerPlacementSelfReqConflict": cfprPowerPlacementSelfReqConflict,
       "cfprPowerPolicyTable": cfprPowerPolicyTable,
       "cfprPowerPolicyEntry": cfprPowerPolicyEntry,
       "cfprPowerPolicyInstanceId": cfprPowerPolicyInstanceId,
       "cfprPowerPolicyDn": cfprPowerPolicyDn,
       "cfprPowerPolicyRn": cfprPowerPolicyRn,
       "cfprPowerPolicyDescr": cfprPowerPolicyDescr,
       "cfprPowerPolicyIntId": cfprPowerPolicyIntId,
       "cfprPowerPolicyName": cfprPowerPolicyName,
       "cfprPowerPolicyOperPrio": cfprPowerPolicyOperPrio,
       "cfprPowerPolicyPolicyLevel": cfprPowerPolicyPolicyLevel,
       "cfprPowerPolicyPolicyOwner": cfprPowerPolicyPolicyOwner,
       "cfprPowerPolicyPrio": cfprPowerPolicyPrio,
       "cfprPowerPrioWghtTable": cfprPowerPrioWghtTable,
       "cfprPowerPrioWghtEntry": cfprPowerPrioWghtEntry,
       "cfprPowerPrioWghtInstanceId": cfprPowerPrioWghtInstanceId,
       "cfprPowerPrioWghtDn": cfprPowerPrioWghtDn,
       "cfprPowerPrioWghtRn": cfprPowerPrioWghtRn,
       "cfprPowerPrioWghtPrio": cfprPowerPrioWghtPrio,
       "cfprPowerPrioWghtWeight": cfprPowerPrioWghtWeight,
       "cfprPowerProfiledPowerTable": cfprPowerProfiledPowerTable,
       "cfprPowerProfiledPowerEntry": cfprPowerProfiledPowerEntry,
       "cfprPowerProfiledPowerInstanceId": cfprPowerProfiledPowerInstanceId,
       "cfprPowerProfiledPowerDn": cfprPowerProfiledPowerDn,
       "cfprPowerProfiledPowerRn": cfprPowerProfiledPowerRn,
       "cfprPowerProfiledPowerAbsMinPostPower": cfprPowerProfiledPowerAbsMinPostPower,
       "cfprPowerProfiledPowerMaxAppPower": cfprPowerProfiledPowerMaxAppPower,
       "cfprPowerProfiledPowerMaxPostPower": cfprPowerProfiledPowerMaxPostPower,
       "cfprPowerProfiledPowerMinAppPower": cfprPowerProfiledPowerMinAppPower,
       "cfprPowerProfiledPowerMinNormPostPower": cfprPowerProfiledPowerMinNormPostPower,
       "cfprPowerProfiledPowerMinPostPower": cfprPowerProfiledPowerMinPostPower,
       "cfprPowerProfiledPowerPreDiscoveryPower": cfprPowerProfiledPowerPreDiscoveryPower,
       "cfprPowerProfiledPowerProfileRunTime": cfprPowerProfiledPowerProfileRunTime,
       "cfprPowerProfiledPowerProfiledBoot": cfprPowerProfiledPowerProfiledBoot,
       "cfprPowerProfiledPowerProfiledMax": cfprPowerProfiledPowerProfiledMax,
       "cfprPowerProfiledPowerProfiledMin": cfprPowerProfiledPowerProfiledMin,
       "cfprPowerProfiledPowerSkipProfiling": cfprPowerProfiledPowerSkipProfiling,
       "cfprPowerRackUnitMemberTable": cfprPowerRackUnitMemberTable,
       "cfprPowerRackUnitMemberEntry": cfprPowerRackUnitMemberEntry,
       "cfprPowerRackUnitMemberInstanceId": cfprPowerRackUnitMemberInstanceId,
       "cfprPowerRackUnitMemberDn": cfprPowerRackUnitMemberDn,
       "cfprPowerRackUnitMemberRn": cfprPowerRackUnitMemberRn,
       "cfprPowerRackUnitMemberId": cfprPowerRackUnitMemberId,
       "cfprPowerRackUnitMemberOperState": cfprPowerRackUnitMemberOperState}
)
