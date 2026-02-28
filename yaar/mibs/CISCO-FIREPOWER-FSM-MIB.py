# SNMP MIB module (CISCO-FIREPOWER-FSM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-FSM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:13 2026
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

(CfprFsmFsmStageStatus,) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprFsmFsmStageStatus")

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

cfprFsmObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32)
)
if mibBuilder.loadTexts:
    cfprFsmObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprFsmObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprFsmObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprFsmObjects.setDescription("MIB representation of the Cisco Firepower FSM management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprFsmStatusTable_Object = MibTable
cfprFsmStatusTable = _CfprFsmStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1)
)
if mibBuilder.loadTexts:
    cfprFsmStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusTable.setDescription("Cisco Firepower fsm:Status managed object table")
_CfprFsmStatusEntry_Object = MibTableRow
cfprFsmStatusEntry = _CfprFsmStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1)
)
cfprFsmStatusEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FSM-MIB", "cfprFsmStatusInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFsmStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusEntry.setDescription("Entry for the cfprFsmStatusTable table.")
_CfprFsmStatusInstanceId_Type = CfprManagedObjectId
_CfprFsmStatusInstanceId_Object = MibTableColumn
cfprFsmStatusInstanceId = _CfprFsmStatusInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 1),
    _CfprFsmStatusInstanceId_Type()
)
cfprFsmStatusInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFsmStatusInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFsmStatusDn_Type = CfprManagedObjectDn
_CfprFsmStatusDn_Object = MibTableColumn
cfprFsmStatusDn = _CfprFsmStatusDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 2),
    _CfprFsmStatusDn_Type()
)
cfprFsmStatusDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusDn.setDescription("Cisco Firepower fsm:Status:dn managed object property")
_CfprFsmStatusRn_Type = SnmpAdminString
_CfprFsmStatusRn_Object = MibTableColumn
cfprFsmStatusRn = _CfprFsmStatusRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 3),
    _CfprFsmStatusRn_Type()
)
cfprFsmStatusRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusRn.setDescription("Cisco Firepower fsm:Status:rn managed object property")
_CfprFsmStatusConvertedEpRef_Type = SnmpAdminString
_CfprFsmStatusConvertedEpRef_Object = MibTableColumn
cfprFsmStatusConvertedEpRef = _CfprFsmStatusConvertedEpRef_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 4),
    _CfprFsmStatusConvertedEpRef_Type()
)
cfprFsmStatusConvertedEpRef.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusConvertedEpRef.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusConvertedEpRef.setDescription("Cisco Firepower fsm:Status:convertedEpRef managed object property")
_CfprFsmStatusDescr_Type = SnmpAdminString
_CfprFsmStatusDescr_Object = MibTableColumn
cfprFsmStatusDescr = _CfprFsmStatusDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 5),
    _CfprFsmStatusDescr_Type()
)
cfprFsmStatusDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusDescr.setDescription("Cisco Firepower fsm:Status:descr managed object property")
_CfprFsmStatusName_Type = SnmpAdminString
_CfprFsmStatusName_Object = MibTableColumn
cfprFsmStatusName = _CfprFsmStatusName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 6),
    _CfprFsmStatusName_Type()
)
cfprFsmStatusName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusName.setDescription("Cisco Firepower fsm:Status:name managed object property")
_CfprFsmStatusObjectClassName_Type = SnmpAdminString
_CfprFsmStatusObjectClassName_Object = MibTableColumn
cfprFsmStatusObjectClassName = _CfprFsmStatusObjectClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 7),
    _CfprFsmStatusObjectClassName_Type()
)
cfprFsmStatusObjectClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusObjectClassName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusObjectClassName.setDescription("Cisco Firepower fsm:Status:objectClassName managed object property")
_CfprFsmStatusRemoteEpRef_Type = SnmpAdminString
_CfprFsmStatusRemoteEpRef_Object = MibTableColumn
cfprFsmStatusRemoteEpRef = _CfprFsmStatusRemoteEpRef_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 8),
    _CfprFsmStatusRemoteEpRef_Type()
)
cfprFsmStatusRemoteEpRef.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusRemoteEpRef.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusRemoteEpRef.setDescription("Cisco Firepower fsm:Status:remoteEpRef managed object property")
_CfprFsmStatusState_Type = CfprFsmFsmStageStatus
_CfprFsmStatusState_Object = MibTableColumn
cfprFsmStatusState = _CfprFsmStatusState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 32, 1, 1, 9),
    _CfprFsmStatusState_Type()
)
cfprFsmStatusState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFsmStatusState.setStatus("current")
if mibBuilder.loadTexts:
    cfprFsmStatusState.setDescription("Cisco Firepower fsm:Status:state managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-FSM-MIB",
    **{"cfprFsmObjects": cfprFsmObjects,
       "cfprFsmStatusTable": cfprFsmStatusTable,
       "cfprFsmStatusEntry": cfprFsmStatusEntry,
       "cfprFsmStatusInstanceId": cfprFsmStatusInstanceId,
       "cfprFsmStatusDn": cfprFsmStatusDn,
       "cfprFsmStatusRn": cfprFsmStatusRn,
       "cfprFsmStatusConvertedEpRef": cfprFsmStatusConvertedEpRef,
       "cfprFsmStatusDescr": cfprFsmStatusDescr,
       "cfprFsmStatusName": cfprFsmStatusName,
       "cfprFsmStatusObjectClassName": cfprFsmStatusObjectClassName,
       "cfprFsmStatusRemoteEpRef": cfprFsmStatusRemoteEpRef,
       "cfprFsmStatusState": cfprFsmStatusState}
)
