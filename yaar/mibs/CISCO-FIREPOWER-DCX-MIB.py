# SNMP MIB module (CISCO-FIREPOWER-DCX-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-DCX-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:24:04 2026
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

(CfprAdaptorLinkState,
 CfprAdaptorServiceState,
 CfprDcxAdminState,
 CfprDcxNsAllocStatus,
 CfprDcxOperState,
 CfprDcxProtState,
 CfprDcxState,
 CfprDcxVIfProtRole,
 CfprDpsecForgedTransmit,
 CfprFabricTrafficDirection,
 CfprFsmLifecycle,
 CfprNetworkConnectionType,
 CfprNetworkLocale,
 CfprNetworkPortRole,
 CfprNetworkPortType,
 CfprNetworkSide,
 CfprNetworkSwitchId,
 CfprNetworkTransport,
 CfprNwctrlAdminState,
 CfprNwctrlLinkFailAction,
 CfprNwctrlRegistrationMode,
 CfprQosHostControl,
 CfprVnicInstantiation) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprAdaptorLinkState",
    "CfprAdaptorServiceState",
    "CfprDcxAdminState",
    "CfprDcxNsAllocStatus",
    "CfprDcxOperState",
    "CfprDcxProtState",
    "CfprDcxState",
    "CfprDcxVIfProtRole",
    "CfprDpsecForgedTransmit",
    "CfprFabricTrafficDirection",
    "CfprFsmLifecycle",
    "CfprNetworkConnectionType",
    "CfprNetworkLocale",
    "CfprNetworkPortRole",
    "CfprNetworkPortType",
    "CfprNetworkSide",
    "CfprNetworkSwitchId",
    "CfprNetworkTransport",
    "CfprNwctrlAdminState",
    "CfprNwctrlLinkFailAction",
    "CfprNwctrlRegistrationMode",
    "CfprQosHostControl",
    "CfprVnicInstantiation")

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

cfprDcxObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14)
)
if mibBuilder.loadTexts:
    cfprDcxObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprDcxObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprDcxObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprDcxObjects.setDescription("MIB representation of the Cisco Firepower DCX management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprDcxFcoeVifEpTable_Object = MibTable
cfprDcxFcoeVifEpTable = _CfprDcxFcoeVifEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 1)
)
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpTable.setDescription("Cisco Firepower dcx:FcoeVifEp managed object table")
_CfprDcxFcoeVifEpEntry_Object = MibTableRow
cfprDcxFcoeVifEpEntry = _CfprDcxFcoeVifEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 1, 1)
)
cfprDcxFcoeVifEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DCX-MIB", "cfprDcxFcoeVifEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpEntry.setDescription("Entry for the cfprDcxFcoeVifEpTable table.")
_CfprDcxFcoeVifEpInstanceId_Type = CfprManagedObjectId
_CfprDcxFcoeVifEpInstanceId_Object = MibTableColumn
cfprDcxFcoeVifEpInstanceId = _CfprDcxFcoeVifEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 1, 1, 1),
    _CfprDcxFcoeVifEpInstanceId_Type()
)
cfprDcxFcoeVifEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDcxFcoeVifEpDn_Type = CfprManagedObjectDn
_CfprDcxFcoeVifEpDn_Object = MibTableColumn
cfprDcxFcoeVifEpDn = _CfprDcxFcoeVifEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 1, 1, 2),
    _CfprDcxFcoeVifEpDn_Type()
)
cfprDcxFcoeVifEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpDn.setDescription("Cisco Firepower dcx:FcoeVifEp:dn managed object property")
_CfprDcxFcoeVifEpRn_Type = SnmpAdminString
_CfprDcxFcoeVifEpRn_Object = MibTableColumn
cfprDcxFcoeVifEpRn = _CfprDcxFcoeVifEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 1, 1, 3),
    _CfprDcxFcoeVifEpRn_Type()
)
cfprDcxFcoeVifEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpRn.setDescription("Cisco Firepower dcx:FcoeVifEp:rn managed object property")
_CfprDcxFcoeVifEpId_Type = Gauge32
_CfprDcxFcoeVifEpId_Object = MibTableColumn
cfprDcxFcoeVifEpId = _CfprDcxFcoeVifEpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 1, 1, 4),
    _CfprDcxFcoeVifEpId_Type()
)
cfprDcxFcoeVifEpId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxFcoeVifEpId.setDescription("Cisco Firepower dcx:FcoeVifEp:id managed object property")
_CfprDcxNsTable_Object = MibTable
cfprDcxNsTable = _CfprDcxNsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2)
)
if mibBuilder.loadTexts:
    cfprDcxNsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsTable.setDescription("Cisco Firepower dcx:Ns managed object table")
_CfprDcxNsEntry_Object = MibTableRow
cfprDcxNsEntry = _CfprDcxNsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1)
)
cfprDcxNsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DCX-MIB", "cfprDcxNsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDcxNsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsEntry.setDescription("Entry for the cfprDcxNsTable table.")
_CfprDcxNsInstanceId_Type = CfprManagedObjectId
_CfprDcxNsInstanceId_Object = MibTableColumn
cfprDcxNsInstanceId = _CfprDcxNsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 1),
    _CfprDcxNsInstanceId_Type()
)
cfprDcxNsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDcxNsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDcxNsDn_Type = CfprManagedObjectDn
_CfprDcxNsDn_Object = MibTableColumn
cfprDcxNsDn = _CfprDcxNsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 2),
    _CfprDcxNsDn_Type()
)
cfprDcxNsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsDn.setDescription("Cisco Firepower dcx:Ns:dn managed object property")
_CfprDcxNsRn_Type = SnmpAdminString
_CfprDcxNsRn_Object = MibTableColumn
cfprDcxNsRn = _CfprDcxNsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 3),
    _CfprDcxNsRn_Type()
)
cfprDcxNsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsRn.setDescription("Cisco Firepower dcx:Ns:rn managed object property")
_CfprDcxNsAllocStatus_Type = CfprDcxNsAllocStatus
_CfprDcxNsAllocStatus_Object = MibTableColumn
cfprDcxNsAllocStatus = _CfprDcxNsAllocStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 4),
    _CfprDcxNsAllocStatus_Type()
)
cfprDcxNsAllocStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsAllocStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsAllocStatus.setDescription("Cisco Firepower dcx:Ns:allocStatus managed object property")
_CfprDcxNsSide_Type = CfprNetworkSide
_CfprDcxNsSide_Object = MibTableColumn
cfprDcxNsSide = _CfprDcxNsSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 5),
    _CfprDcxNsSide_Type()
)
cfprDcxNsSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsSide.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsSide.setDescription("Cisco Firepower dcx:Ns:side managed object property")
_CfprDcxNsSize_Type = Gauge32
_CfprDcxNsSize_Object = MibTableColumn
cfprDcxNsSize = _CfprDcxNsSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 6),
    _CfprDcxNsSize_Type()
)
cfprDcxNsSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsSize.setDescription("Cisco Firepower dcx:Ns:size managed object property")
_CfprDcxNsSwitchId_Type = CfprNetworkSwitchId
_CfprDcxNsSwitchId_Object = MibTableColumn
cfprDcxNsSwitchId = _CfprDcxNsSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 7),
    _CfprDcxNsSwitchId_Type()
)
cfprDcxNsSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsSwitchId.setDescription("Cisco Firepower dcx:Ns:switchId managed object property")
_CfprDcxNsUsed_Type = Gauge32
_CfprDcxNsUsed_Object = MibTableColumn
cfprDcxNsUsed = _CfprDcxNsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 2, 1, 8),
    _CfprDcxNsUsed_Type()
)
cfprDcxNsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxNsUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxNsUsed.setDescription("Cisco Firepower dcx:Ns:used managed object property")
_CfprDcxUniverseTable_Object = MibTable
cfprDcxUniverseTable = _CfprDcxUniverseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 3)
)
if mibBuilder.loadTexts:
    cfprDcxUniverseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxUniverseTable.setDescription("Cisco Firepower dcx:Universe managed object table")
_CfprDcxUniverseEntry_Object = MibTableRow
cfprDcxUniverseEntry = _CfprDcxUniverseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 3, 1)
)
cfprDcxUniverseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DCX-MIB", "cfprDcxUniverseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDcxUniverseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxUniverseEntry.setDescription("Entry for the cfprDcxUniverseTable table.")
_CfprDcxUniverseInstanceId_Type = CfprManagedObjectId
_CfprDcxUniverseInstanceId_Object = MibTableColumn
cfprDcxUniverseInstanceId = _CfprDcxUniverseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 3, 1, 1),
    _CfprDcxUniverseInstanceId_Type()
)
cfprDcxUniverseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDcxUniverseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxUniverseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDcxUniverseDn_Type = CfprManagedObjectDn
_CfprDcxUniverseDn_Object = MibTableColumn
cfprDcxUniverseDn = _CfprDcxUniverseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 3, 1, 2),
    _CfprDcxUniverseDn_Type()
)
cfprDcxUniverseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxUniverseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxUniverseDn.setDescription("Cisco Firepower dcx:Universe:dn managed object property")
_CfprDcxUniverseRn_Type = SnmpAdminString
_CfprDcxUniverseRn_Object = MibTableColumn
cfprDcxUniverseRn = _CfprDcxUniverseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 3, 1, 3),
    _CfprDcxUniverseRn_Type()
)
cfprDcxUniverseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxUniverseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxUniverseRn.setDescription("Cisco Firepower dcx:Universe:rn managed object property")
_CfprDcxVIfTable_Object = MibTable
cfprDcxVIfTable = _CfprDcxVIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4)
)
if mibBuilder.loadTexts:
    cfprDcxVIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfTable.setDescription("Cisco Firepower dcx:VIf managed object table")
_CfprDcxVIfEntry_Object = MibTableRow
cfprDcxVIfEntry = _CfprDcxVIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1)
)
cfprDcxVIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DCX-MIB", "cfprDcxVIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDcxVIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfEntry.setDescription("Entry for the cfprDcxVIfTable table.")
_CfprDcxVIfInstanceId_Type = CfprManagedObjectId
_CfprDcxVIfInstanceId_Object = MibTableColumn
cfprDcxVIfInstanceId = _CfprDcxVIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 1),
    _CfprDcxVIfInstanceId_Type()
)
cfprDcxVIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDcxVIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDcxVIfDn_Type = CfprManagedObjectDn
_CfprDcxVIfDn_Object = MibTableColumn
cfprDcxVIfDn = _CfprDcxVIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 2),
    _CfprDcxVIfDn_Type()
)
cfprDcxVIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfDn.setDescription("Cisco Firepower dcx:VIf:dn managed object property")
_CfprDcxVIfRn_Type = SnmpAdminString
_CfprDcxVIfRn_Object = MibTableColumn
cfprDcxVIfRn = _CfprDcxVIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 3),
    _CfprDcxVIfRn_Type()
)
cfprDcxVIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfRn.setDescription("Cisco Firepower dcx:VIf:rn managed object property")
_CfprDcxVIfAdminState_Type = CfprDcxAdminState
_CfprDcxVIfAdminState_Object = MibTableColumn
cfprDcxVIfAdminState = _CfprDcxVIfAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 4),
    _CfprDcxVIfAdminState_Type()
)
cfprDcxVIfAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfAdminState.setDescription("Cisco Firepower dcx:VIf:adminState managed object property")
_CfprDcxVIfCookie_Type = Unsigned64
_CfprDcxVIfCookie_Object = MibTableColumn
cfprDcxVIfCookie = _CfprDcxVIfCookie_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 5),
    _CfprDcxVIfCookie_Type()
)
cfprDcxVIfCookie.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfCookie.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfCookie.setDescription("Cisco Firepower dcx:VIf:cookie managed object property")
_CfprDcxVIfEpDn_Type = SnmpAdminString
_CfprDcxVIfEpDn_Object = MibTableColumn
cfprDcxVIfEpDn = _CfprDcxVIfEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 6),
    _CfprDcxVIfEpDn_Type()
)
cfprDcxVIfEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfEpDn.setDescription("Cisco Firepower dcx:VIf:epDn managed object property")
_CfprDcxVIfId_Type = Gauge32
_CfprDcxVIfId_Object = MibTableColumn
cfprDcxVIfId = _CfprDcxVIfId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 7),
    _CfprDcxVIfId_Type()
)
cfprDcxVIfId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfId.setDescription("Cisco Firepower dcx:VIf:id managed object property")
_CfprDcxVIfIfRole_Type = CfprNetworkPortRole
_CfprDcxVIfIfRole_Object = MibTableColumn
cfprDcxVIfIfRole = _CfprDcxVIfIfRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 8),
    _CfprDcxVIfIfRole_Type()
)
cfprDcxVIfIfRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfIfRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfIfRole.setDescription("Cisco Firepower dcx:VIf:ifRole managed object property")
_CfprDcxVIfIfType_Type = CfprNetworkPortType
_CfprDcxVIfIfType_Object = MibTableColumn
cfprDcxVIfIfType = _CfprDcxVIfIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 9),
    _CfprDcxVIfIfType_Type()
)
cfprDcxVIfIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfIfType.setDescription("Cisco Firepower dcx:VIf:ifType managed object property")
_CfprDcxVIfInstType_Type = CfprVnicInstantiation
_CfprDcxVIfInstType_Object = MibTableColumn
cfprDcxVIfInstType = _CfprDcxVIfInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 10),
    _CfprDcxVIfInstType_Type()
)
cfprDcxVIfInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfInstType.setDescription("Cisco Firepower dcx:VIf:instType managed object property")
_CfprDcxVIfLc_Type = CfprFsmLifecycle
_CfprDcxVIfLc_Object = MibTableColumn
cfprDcxVIfLc = _CfprDcxVIfLc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 11),
    _CfprDcxVIfLc_Type()
)
cfprDcxVIfLc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfLc.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfLc.setDescription("Cisco Firepower dcx:VIf:lc managed object property")
_CfprDcxVIfLinkState_Type = CfprAdaptorLinkState
_CfprDcxVIfLinkState_Object = MibTableColumn
cfprDcxVIfLinkState = _CfprDcxVIfLinkState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 12),
    _CfprDcxVIfLinkState_Type()
)
cfprDcxVIfLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfLinkState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfLinkState.setDescription("Cisco Firepower dcx:VIf:linkState managed object property")
_CfprDcxVIfLocale_Type = CfprNetworkLocale
_CfprDcxVIfLocale_Object = MibTableColumn
cfprDcxVIfLocale = _CfprDcxVIfLocale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 13),
    _CfprDcxVIfLocale_Type()
)
cfprDcxVIfLocale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfLocale.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfLocale.setDescription("Cisco Firepower dcx:VIf:locale managed object property")
_CfprDcxVIfName_Type = SnmpAdminString
_CfprDcxVIfName_Object = MibTableColumn
cfprDcxVIfName = _CfprDcxVIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 14),
    _CfprDcxVIfName_Type()
)
cfprDcxVIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfName.setDescription("Cisco Firepower dcx:VIf:name managed object property")
_CfprDcxVIfOperState_Type = CfprDcxOperState
_CfprDcxVIfOperState_Object = MibTableColumn
cfprDcxVIfOperState = _CfprDcxVIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 15),
    _CfprDcxVIfOperState_Type()
)
cfprDcxVIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfOperState.setDescription("Cisco Firepower dcx:VIf:operState managed object property")
_CfprDcxVIfPeerDn_Type = SnmpAdminString
_CfprDcxVIfPeerDn_Object = MibTableColumn
cfprDcxVIfPeerDn = _CfprDcxVIfPeerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 16),
    _CfprDcxVIfPeerDn_Type()
)
cfprDcxVIfPeerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfPeerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfPeerDn.setDescription("Cisco Firepower dcx:VIf:peerDn managed object property")
_CfprDcxVIfProtPeerId_Type = Gauge32
_CfprDcxVIfProtPeerId_Object = MibTableColumn
cfprDcxVIfProtPeerId = _CfprDcxVIfProtPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 17),
    _CfprDcxVIfProtPeerId_Type()
)
cfprDcxVIfProtPeerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfProtPeerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfProtPeerId.setDescription("Cisco Firepower dcx:VIf:protPeerId managed object property")
_CfprDcxVIfProtRole_Type = CfprDcxVIfProtRole
_CfprDcxVIfProtRole_Object = MibTableColumn
cfprDcxVIfProtRole = _CfprDcxVIfProtRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 18),
    _CfprDcxVIfProtRole_Type()
)
cfprDcxVIfProtRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfProtRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfProtRole.setDescription("Cisco Firepower dcx:VIf:protRole managed object property")
_CfprDcxVIfProtState_Type = CfprDcxProtState
_CfprDcxVIfProtState_Object = MibTableColumn
cfprDcxVIfProtState = _CfprDcxVIfProtState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 19),
    _CfprDcxVIfProtState_Type()
)
cfprDcxVIfProtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfProtState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfProtState.setDescription("Cisco Firepower dcx:VIf:protState managed object property")
_CfprDcxVIfQosControl_Type = CfprQosHostControl
_CfprDcxVIfQosControl_Object = MibTableColumn
cfprDcxVIfQosControl = _CfprDcxVIfQosControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 20),
    _CfprDcxVIfQosControl_Type()
)
cfprDcxVIfQosControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfQosControl.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfQosControl.setDescription("Cisco Firepower dcx:VIf:qosControl managed object property")
_CfprDcxVIfState_Type = CfprDcxState
_CfprDcxVIfState_Object = MibTableColumn
cfprDcxVIfState = _CfprDcxVIfState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 21),
    _CfprDcxVIfState_Type()
)
cfprDcxVIfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfState.setDescription("Cisco Firepower dcx:VIf:state managed object property")
_CfprDcxVIfSwitchId_Type = CfprNetworkSwitchId
_CfprDcxVIfSwitchId_Object = MibTableColumn
cfprDcxVIfSwitchId = _CfprDcxVIfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 22),
    _CfprDcxVIfSwitchId_Type()
)
cfprDcxVIfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfSwitchId.setDescription("Cisco Firepower dcx:VIf:switchId managed object property")
_CfprDcxVIfTag_Type = Gauge32
_CfprDcxVIfTag_Object = MibTableColumn
cfprDcxVIfTag = _CfprDcxVIfTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 23),
    _CfprDcxVIfTag_Type()
)
cfprDcxVIfTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfTag.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfTag.setDescription("Cisco Firepower dcx:VIf:tag managed object property")
_CfprDcxVIfTransport_Type = CfprNetworkTransport
_CfprDcxVIfTransport_Object = MibTableColumn
cfprDcxVIfTransport = _CfprDcxVIfTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 24),
    _CfprDcxVIfTransport_Type()
)
cfprDcxVIfTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfTransport.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfTransport.setDescription("Cisco Firepower dcx:VIf:transport managed object property")
_CfprDcxVIfType_Type = CfprNetworkConnectionType
_CfprDcxVIfType_Object = MibTableColumn
cfprDcxVIfType = _CfprDcxVIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 25),
    _CfprDcxVIfType_Type()
)
cfprDcxVIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfType.setDescription("Cisco Firepower dcx:VIf:type managed object property")
_CfprDcxVIfServiceState_Type = CfprAdaptorServiceState
_CfprDcxVIfServiceState_Object = MibTableColumn
cfprDcxVIfServiceState = _CfprDcxVIfServiceState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 26),
    _CfprDcxVIfServiceState_Type()
)
cfprDcxVIfServiceState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfServiceState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfServiceState.setDescription("Cisco Firepower dcx:VIf:serviceState managed object property")
_CfprDcxVIfVcAdminState_Type = CfprDcxAdminState
_CfprDcxVIfVcAdminState_Object = MibTableColumn
cfprDcxVIfVcAdminState = _CfprDcxVIfVcAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 4, 1, 27),
    _CfprDcxVIfVcAdminState_Type()
)
cfprDcxVIfVcAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVIfVcAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVIfVcAdminState.setDescription("Cisco Firepower dcx:VIf:vcAdminState managed object property")
_CfprDcxVcTable_Object = MibTable
cfprDcxVcTable = _CfprDcxVcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5)
)
if mibBuilder.loadTexts:
    cfprDcxVcTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcTable.setDescription("Cisco Firepower dcx:Vc managed object table")
_CfprDcxVcEntry_Object = MibTableRow
cfprDcxVcEntry = _CfprDcxVcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1)
)
cfprDcxVcEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DCX-MIB", "cfprDcxVcInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDcxVcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcEntry.setDescription("Entry for the cfprDcxVcTable table.")
_CfprDcxVcInstanceId_Type = CfprManagedObjectId
_CfprDcxVcInstanceId_Object = MibTableColumn
cfprDcxVcInstanceId = _CfprDcxVcInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 1),
    _CfprDcxVcInstanceId_Type()
)
cfprDcxVcInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDcxVcInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDcxVcDn_Type = CfprManagedObjectDn
_CfprDcxVcDn_Object = MibTableColumn
cfprDcxVcDn = _CfprDcxVcDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 2),
    _CfprDcxVcDn_Type()
)
cfprDcxVcDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcDn.setDescription("Cisco Firepower dcx:Vc:dn managed object property")
_CfprDcxVcRn_Type = SnmpAdminString
_CfprDcxVcRn_Object = MibTableColumn
cfprDcxVcRn = _CfprDcxVcRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 3),
    _CfprDcxVcRn_Type()
)
cfprDcxVcRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcRn.setDescription("Cisco Firepower dcx:Vc:rn managed object property")
_CfprDcxVcAdminState_Type = CfprDcxAdminState
_CfprDcxVcAdminState_Object = MibTableColumn
cfprDcxVcAdminState = _CfprDcxVcAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 4),
    _CfprDcxVcAdminState_Type()
)
cfprDcxVcAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcAdminState.setDescription("Cisco Firepower dcx:Vc:adminState managed object property")
_CfprDcxVcAllowDtagVlan_Type = TruthValue
_CfprDcxVcAllowDtagVlan_Object = MibTableColumn
cfprDcxVcAllowDtagVlan = _CfprDcxVcAllowDtagVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 5),
    _CfprDcxVcAllowDtagVlan_Type()
)
cfprDcxVcAllowDtagVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcAllowDtagVlan.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcAllowDtagVlan.setDescription("Cisco Firepower dcx:Vc:allowDtagVlan managed object property")
_CfprDcxVcBorderAggrPortId_Type = Gauge32
_CfprDcxVcBorderAggrPortId_Object = MibTableColumn
cfprDcxVcBorderAggrPortId = _CfprDcxVcBorderAggrPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 6),
    _CfprDcxVcBorderAggrPortId_Type()
)
cfprDcxVcBorderAggrPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcBorderAggrPortId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcBorderAggrPortId.setDescription("Cisco Firepower dcx:Vc:borderAggrPortId managed object property")
_CfprDcxVcBorderPortId_Type = Gauge32
_CfprDcxVcBorderPortId_Object = MibTableColumn
cfprDcxVcBorderPortId = _CfprDcxVcBorderPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 7),
    _CfprDcxVcBorderPortId_Type()
)
cfprDcxVcBorderPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcBorderPortId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcBorderPortId.setDescription("Cisco Firepower dcx:Vc:borderPortId managed object property")
_CfprDcxVcBorderSlotId_Type = Gauge32
_CfprDcxVcBorderSlotId_Object = MibTableColumn
cfprDcxVcBorderSlotId = _CfprDcxVcBorderSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 8),
    _CfprDcxVcBorderSlotId_Type()
)
cfprDcxVcBorderSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcBorderSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcBorderSlotId.setDescription("Cisco Firepower dcx:Vc:borderSlotId managed object property")
_CfprDcxVcBorderVfcId_Type = Gauge32
_CfprDcxVcBorderVfcId_Object = MibTableColumn
cfprDcxVcBorderVfcId = _CfprDcxVcBorderVfcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 9),
    _CfprDcxVcBorderVfcId_Type()
)
cfprDcxVcBorderVfcId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcBorderVfcId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcBorderVfcId.setDescription("Cisco Firepower dcx:Vc:borderVfcId managed object property")
_CfprDcxVcCdp_Type = CfprNwctrlAdminState
_CfprDcxVcCdp_Object = MibTableColumn
cfprDcxVcCdp = _CfprDcxVcCdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 10),
    _CfprDcxVcCdp_Type()
)
cfprDcxVcCdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcCdp.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcCdp.setDescription("Cisco Firepower dcx:Vc:cdp managed object property")
_CfprDcxVcCookie_Type = Unsigned64
_CfprDcxVcCookie_Object = MibTableColumn
cfprDcxVcCookie = _CfprDcxVcCookie_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 11),
    _CfprDcxVcCookie_Type()
)
cfprDcxVcCookie.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcCookie.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcCookie.setDescription("Cisco Firepower dcx:Vc:cookie managed object property")
_CfprDcxVcCos_Type = Gauge32
_CfprDcxVcCos_Object = MibTableColumn
cfprDcxVcCos = _CfprDcxVcCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 12),
    _CfprDcxVcCos_Type()
)
cfprDcxVcCos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcCos.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcCos.setDescription("Cisco Firepower dcx:Vc:cos managed object property")
_CfprDcxVcDerivedFromId_Type = Gauge32
_CfprDcxVcDerivedFromId_Object = MibTableColumn
cfprDcxVcDerivedFromId = _CfprDcxVcDerivedFromId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 13),
    _CfprDcxVcDerivedFromId_Type()
)
cfprDcxVcDerivedFromId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcDerivedFromId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcDerivedFromId.setDescription("Cisco Firepower dcx:Vc:derivedFromId managed object property")
_CfprDcxVcEncap_Type = Gauge32
_CfprDcxVcEncap_Object = MibTableColumn
cfprDcxVcEncap = _CfprDcxVcEncap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 14),
    _CfprDcxVcEncap_Type()
)
cfprDcxVcEncap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcEncap.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcEncap.setDescription("Cisco Firepower dcx:Vc:encap managed object property")
_CfprDcxVcFcoeId_Type = Gauge32
_CfprDcxVcFcoeId_Object = MibTableColumn
cfprDcxVcFcoeId = _CfprDcxVcFcoeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 15),
    _CfprDcxVcFcoeId_Type()
)
cfprDcxVcFcoeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcFcoeId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcFcoeId.setDescription("Cisco Firepower dcx:Vc:fcoeId managed object property")
_CfprDcxVcFltAggr_Type = Unsigned64
_CfprDcxVcFltAggr_Object = MibTableColumn
cfprDcxVcFltAggr = _CfprDcxVcFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 16),
    _CfprDcxVcFltAggr_Type()
)
cfprDcxVcFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcFltAggr.setDescription("Cisco Firepower dcx:Vc:fltAggr managed object property")
_CfprDcxVcForgeMac_Type = CfprDpsecForgedTransmit
_CfprDcxVcForgeMac_Object = MibTableColumn
cfprDcxVcForgeMac = _CfprDcxVcForgeMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 17),
    _CfprDcxVcForgeMac_Type()
)
cfprDcxVcForgeMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcForgeMac.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcForgeMac.setDescription("Cisco Firepower dcx:Vc:forgeMac managed object property")
_CfprDcxVcId_Type = Gauge32
_CfprDcxVcId_Object = MibTableColumn
cfprDcxVcId = _CfprDcxVcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 18),
    _CfprDcxVcId_Type()
)
cfprDcxVcId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcId.setDescription("Cisco Firepower dcx:Vc:id managed object property")
_CfprDcxVcInstType_Type = CfprVnicInstantiation
_CfprDcxVcInstType_Object = MibTableColumn
cfprDcxVcInstType = _CfprDcxVcInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 19),
    _CfprDcxVcInstType_Type()
)
cfprDcxVcInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcInstType.setDescription("Cisco Firepower dcx:Vc:instType managed object property")
_CfprDcxVcLc_Type = CfprFsmLifecycle
_CfprDcxVcLc_Object = MibTableColumn
cfprDcxVcLc = _CfprDcxVcLc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 20),
    _CfprDcxVcLc_Type()
)
cfprDcxVcLc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcLc.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcLc.setDescription("Cisco Firepower dcx:Vc:lc managed object property")
_CfprDcxVcLinkState_Type = CfprAdaptorLinkState
_CfprDcxVcLinkState_Object = MibTableColumn
cfprDcxVcLinkState = _CfprDcxVcLinkState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 21),
    _CfprDcxVcLinkState_Type()
)
cfprDcxVcLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcLinkState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcLinkState.setDescription("Cisco Firepower dcx:Vc:linkState managed object property")
_CfprDcxVcLocale_Type = CfprNetworkLocale
_CfprDcxVcLocale_Object = MibTableColumn
cfprDcxVcLocale = _CfprDcxVcLocale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 22),
    _CfprDcxVcLocale_Type()
)
cfprDcxVcLocale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcLocale.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcLocale.setDescription("Cisco Firepower dcx:Vc:locale managed object property")
_CfprDcxVcMacRegisterMode_Type = CfprNwctrlRegistrationMode
_CfprDcxVcMacRegisterMode_Object = MibTableColumn
cfprDcxVcMacRegisterMode = _CfprDcxVcMacRegisterMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 23),
    _CfprDcxVcMacRegisterMode_Type()
)
cfprDcxVcMacRegisterMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcMacRegisterMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcMacRegisterMode.setDescription("Cisco Firepower dcx:Vc:macRegisterMode managed object property")
_CfprDcxVcMonTrafDir_Type = CfprFabricTrafficDirection
_CfprDcxVcMonTrafDir_Object = MibTableColumn
cfprDcxVcMonTrafDir = _CfprDcxVcMonTrafDir_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 24),
    _CfprDcxVcMonTrafDir_Type()
)
cfprDcxVcMonTrafDir.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcMonTrafDir.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcMonTrafDir.setDescription("Cisco Firepower dcx:Vc:monTrafDir managed object property")
_CfprDcxVcName_Type = SnmpAdminString
_CfprDcxVcName_Object = MibTableColumn
cfprDcxVcName = _CfprDcxVcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 25),
    _CfprDcxVcName_Type()
)
cfprDcxVcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcName.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcName.setDescription("Cisco Firepower dcx:Vc:name managed object property")
_CfprDcxVcOperBorderAggrPortId_Type = Gauge32
_CfprDcxVcOperBorderAggrPortId_Object = MibTableColumn
cfprDcxVcOperBorderAggrPortId = _CfprDcxVcOperBorderAggrPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 26),
    _CfprDcxVcOperBorderAggrPortId_Type()
)
cfprDcxVcOperBorderAggrPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcOperBorderAggrPortId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcOperBorderAggrPortId.setDescription("Cisco Firepower dcx:Vc:operBorderAggrPortId managed object property")
_CfprDcxVcOperBorderPortId_Type = Gauge32
_CfprDcxVcOperBorderPortId_Object = MibTableColumn
cfprDcxVcOperBorderPortId = _CfprDcxVcOperBorderPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 27),
    _CfprDcxVcOperBorderPortId_Type()
)
cfprDcxVcOperBorderPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcOperBorderPortId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcOperBorderPortId.setDescription("Cisco Firepower dcx:Vc:operBorderPortId managed object property")
_CfprDcxVcOperBorderSlotId_Type = Gauge32
_CfprDcxVcOperBorderSlotId_Object = MibTableColumn
cfprDcxVcOperBorderSlotId = _CfprDcxVcOperBorderSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 28),
    _CfprDcxVcOperBorderSlotId_Type()
)
cfprDcxVcOperBorderSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcOperBorderSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcOperBorderSlotId.setDescription("Cisco Firepower dcx:Vc:operBorderSlotId managed object property")
_CfprDcxVcOperState_Type = CfprDcxOperState
_CfprDcxVcOperState_Object = MibTableColumn
cfprDcxVcOperState = _CfprDcxVcOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 29),
    _CfprDcxVcOperState_Type()
)
cfprDcxVcOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcOperState.setDescription("Cisco Firepower dcx:Vc:operState managed object property")
_CfprDcxVcPeerId_Type = Gauge32
_CfprDcxVcPeerId_Object = MibTableColumn
cfprDcxVcPeerId = _CfprDcxVcPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 30),
    _CfprDcxVcPeerId_Type()
)
cfprDcxVcPeerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcPeerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcPeerId.setDescription("Cisco Firepower dcx:Vc:peerId managed object property")
_CfprDcxVcProtState_Type = CfprDcxProtState
_CfprDcxVcProtState_Object = MibTableColumn
cfprDcxVcProtState = _CfprDcxVcProtState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 31),
    _CfprDcxVcProtState_Type()
)
cfprDcxVcProtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcProtState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcProtState.setDescription("Cisco Firepower dcx:Vc:protState managed object property")
_CfprDcxVcQosPolicyDn_Type = SnmpAdminString
_CfprDcxVcQosPolicyDn_Object = MibTableColumn
cfprDcxVcQosPolicyDn = _CfprDcxVcQosPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 32),
    _CfprDcxVcQosPolicyDn_Type()
)
cfprDcxVcQosPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcQosPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcQosPolicyDn.setDescription("Cisco Firepower dcx:Vc:qosPolicyDn managed object property")
_CfprDcxVcQosPolicyId_Type = SnmpAdminString
_CfprDcxVcQosPolicyId_Object = MibTableColumn
cfprDcxVcQosPolicyId = _CfprDcxVcQosPolicyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 33),
    _CfprDcxVcQosPolicyId_Type()
)
cfprDcxVcQosPolicyId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcQosPolicyId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcQosPolicyId.setDescription("Cisco Firepower dcx:Vc:qosPolicyId managed object property")
_CfprDcxVcRole_Type = CfprNetworkPortRole
_CfprDcxVcRole_Object = MibTableColumn
cfprDcxVcRole = _CfprDcxVcRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 34),
    _CfprDcxVcRole_Type()
)
cfprDcxVcRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcRole.setDescription("Cisco Firepower dcx:Vc:role managed object property")
_CfprDcxVcState_Type = CfprDcxState
_CfprDcxVcState_Object = MibTableColumn
cfprDcxVcState = _CfprDcxVcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 35),
    _CfprDcxVcState_Type()
)
cfprDcxVcState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcState.setDescription("Cisco Firepower dcx:Vc:state managed object property")
_CfprDcxVcStateQual_Type = SnmpAdminString
_CfprDcxVcStateQual_Object = MibTableColumn
cfprDcxVcStateQual = _CfprDcxVcStateQual_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 36),
    _CfprDcxVcStateQual_Type()
)
cfprDcxVcStateQual.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcStateQual.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcStateQual.setDescription("Cisco Firepower dcx:Vc:stateQual managed object property")
_CfprDcxVcSwitchId_Type = CfprNetworkSwitchId
_CfprDcxVcSwitchId_Object = MibTableColumn
cfprDcxVcSwitchId = _CfprDcxVcSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 37),
    _CfprDcxVcSwitchId_Type()
)
cfprDcxVcSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcSwitchId.setDescription("Cisco Firepower dcx:Vc:switchId managed object property")
_CfprDcxVcTag_Type = Gauge32
_CfprDcxVcTag_Object = MibTableColumn
cfprDcxVcTag = _CfprDcxVcTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 38),
    _CfprDcxVcTag_Type()
)
cfprDcxVcTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcTag.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcTag.setDescription("Cisco Firepower dcx:Vc:tag managed object property")
_CfprDcxVcTransport_Type = CfprNetworkTransport
_CfprDcxVcTransport_Object = MibTableColumn
cfprDcxVcTransport = _CfprDcxVcTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 39),
    _CfprDcxVcTransport_Type()
)
cfprDcxVcTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcTransport.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcTransport.setDescription("Cisco Firepower dcx:Vc:transport managed object property")
_CfprDcxVcType_Type = CfprNetworkConnectionType
_CfprDcxVcType_Object = MibTableColumn
cfprDcxVcType = _CfprDcxVcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 40),
    _CfprDcxVcType_Type()
)
cfprDcxVcType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcType.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcType.setDescription("Cisco Firepower dcx:Vc:type managed object property")
_CfprDcxVcUplinkFailAction_Type = CfprNwctrlLinkFailAction
_CfprDcxVcUplinkFailAction_Object = MibTableColumn
cfprDcxVcUplinkFailAction = _CfprDcxVcUplinkFailAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 41),
    _CfprDcxVcUplinkFailAction_Type()
)
cfprDcxVcUplinkFailAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcUplinkFailAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcUplinkFailAction.setDescription("Cisco Firepower dcx:Vc:uplinkFailAction managed object property")
_CfprDcxVcVnic_Type = SnmpAdminString
_CfprDcxVcVnic_Object = MibTableColumn
cfprDcxVcVnic = _CfprDcxVcVnic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 42),
    _CfprDcxVcVnic_Type()
)
cfprDcxVcVnic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcVnic.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcVnic.setDescription("Cisco Firepower dcx:Vc:vnic managed object property")
_CfprDcxVcServiceState_Type = CfprAdaptorServiceState
_CfprDcxVcServiceState_Object = MibTableColumn
cfprDcxVcServiceState = _CfprDcxVcServiceState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 5, 1, 43),
    _CfprDcxVcServiceState_Type()
)
cfprDcxVcServiceState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVcServiceState.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVcServiceState.setDescription("Cisco Firepower dcx:Vc:serviceState managed object property")
_CfprDcxVifEpTable_Object = MibTable
cfprDcxVifEpTable = _CfprDcxVifEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 6)
)
if mibBuilder.loadTexts:
    cfprDcxVifEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVifEpTable.setDescription("Cisco Firepower dcx:VifEp managed object table")
_CfprDcxVifEpEntry_Object = MibTableRow
cfprDcxVifEpEntry = _CfprDcxVifEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 6, 1)
)
cfprDcxVifEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DCX-MIB", "cfprDcxVifEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDcxVifEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVifEpEntry.setDescription("Entry for the cfprDcxVifEpTable table.")
_CfprDcxVifEpInstanceId_Type = CfprManagedObjectId
_CfprDcxVifEpInstanceId_Object = MibTableColumn
cfprDcxVifEpInstanceId = _CfprDcxVifEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 6, 1, 1),
    _CfprDcxVifEpInstanceId_Type()
)
cfprDcxVifEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDcxVifEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVifEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDcxVifEpDn_Type = CfprManagedObjectDn
_CfprDcxVifEpDn_Object = MibTableColumn
cfprDcxVifEpDn = _CfprDcxVifEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 6, 1, 2),
    _CfprDcxVifEpDn_Type()
)
cfprDcxVifEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVifEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVifEpDn.setDescription("Cisco Firepower dcx:VifEp:dn managed object property")
_CfprDcxVifEpRn_Type = SnmpAdminString
_CfprDcxVifEpRn_Object = MibTableColumn
cfprDcxVifEpRn = _CfprDcxVifEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 6, 1, 3),
    _CfprDcxVifEpRn_Type()
)
cfprDcxVifEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVifEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVifEpRn.setDescription("Cisco Firepower dcx:VifEp:rn managed object property")
_CfprDcxVifEpId_Type = Gauge32
_CfprDcxVifEpId_Object = MibTableColumn
cfprDcxVifEpId = _CfprDcxVifEpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 14, 6, 1, 4),
    _CfprDcxVifEpId_Type()
)
cfprDcxVifEpId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDcxVifEpId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDcxVifEpId.setDescription("Cisco Firepower dcx:VifEp:id managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-DCX-MIB",
    **{"cfprDcxObjects": cfprDcxObjects,
       "cfprDcxFcoeVifEpTable": cfprDcxFcoeVifEpTable,
       "cfprDcxFcoeVifEpEntry": cfprDcxFcoeVifEpEntry,
       "cfprDcxFcoeVifEpInstanceId": cfprDcxFcoeVifEpInstanceId,
       "cfprDcxFcoeVifEpDn": cfprDcxFcoeVifEpDn,
       "cfprDcxFcoeVifEpRn": cfprDcxFcoeVifEpRn,
       "cfprDcxFcoeVifEpId": cfprDcxFcoeVifEpId,
       "cfprDcxNsTable": cfprDcxNsTable,
       "cfprDcxNsEntry": cfprDcxNsEntry,
       "cfprDcxNsInstanceId": cfprDcxNsInstanceId,
       "cfprDcxNsDn": cfprDcxNsDn,
       "cfprDcxNsRn": cfprDcxNsRn,
       "cfprDcxNsAllocStatus": cfprDcxNsAllocStatus,
       "cfprDcxNsSide": cfprDcxNsSide,
       "cfprDcxNsSize": cfprDcxNsSize,
       "cfprDcxNsSwitchId": cfprDcxNsSwitchId,
       "cfprDcxNsUsed": cfprDcxNsUsed,
       "cfprDcxUniverseTable": cfprDcxUniverseTable,
       "cfprDcxUniverseEntry": cfprDcxUniverseEntry,
       "cfprDcxUniverseInstanceId": cfprDcxUniverseInstanceId,
       "cfprDcxUniverseDn": cfprDcxUniverseDn,
       "cfprDcxUniverseRn": cfprDcxUniverseRn,
       "cfprDcxVIfTable": cfprDcxVIfTable,
       "cfprDcxVIfEntry": cfprDcxVIfEntry,
       "cfprDcxVIfInstanceId": cfprDcxVIfInstanceId,
       "cfprDcxVIfDn": cfprDcxVIfDn,
       "cfprDcxVIfRn": cfprDcxVIfRn,
       "cfprDcxVIfAdminState": cfprDcxVIfAdminState,
       "cfprDcxVIfCookie": cfprDcxVIfCookie,
       "cfprDcxVIfEpDn": cfprDcxVIfEpDn,
       "cfprDcxVIfId": cfprDcxVIfId,
       "cfprDcxVIfIfRole": cfprDcxVIfIfRole,
       "cfprDcxVIfIfType": cfprDcxVIfIfType,
       "cfprDcxVIfInstType": cfprDcxVIfInstType,
       "cfprDcxVIfLc": cfprDcxVIfLc,
       "cfprDcxVIfLinkState": cfprDcxVIfLinkState,
       "cfprDcxVIfLocale": cfprDcxVIfLocale,
       "cfprDcxVIfName": cfprDcxVIfName,
       "cfprDcxVIfOperState": cfprDcxVIfOperState,
       "cfprDcxVIfPeerDn": cfprDcxVIfPeerDn,
       "cfprDcxVIfProtPeerId": cfprDcxVIfProtPeerId,
       "cfprDcxVIfProtRole": cfprDcxVIfProtRole,
       "cfprDcxVIfProtState": cfprDcxVIfProtState,
       "cfprDcxVIfQosControl": cfprDcxVIfQosControl,
       "cfprDcxVIfState": cfprDcxVIfState,
       "cfprDcxVIfSwitchId": cfprDcxVIfSwitchId,
       "cfprDcxVIfTag": cfprDcxVIfTag,
       "cfprDcxVIfTransport": cfprDcxVIfTransport,
       "cfprDcxVIfType": cfprDcxVIfType,
       "cfprDcxVIfServiceState": cfprDcxVIfServiceState,
       "cfprDcxVIfVcAdminState": cfprDcxVIfVcAdminState,
       "cfprDcxVcTable": cfprDcxVcTable,
       "cfprDcxVcEntry": cfprDcxVcEntry,
       "cfprDcxVcInstanceId": cfprDcxVcInstanceId,
       "cfprDcxVcDn": cfprDcxVcDn,
       "cfprDcxVcRn": cfprDcxVcRn,
       "cfprDcxVcAdminState": cfprDcxVcAdminState,
       "cfprDcxVcAllowDtagVlan": cfprDcxVcAllowDtagVlan,
       "cfprDcxVcBorderAggrPortId": cfprDcxVcBorderAggrPortId,
       "cfprDcxVcBorderPortId": cfprDcxVcBorderPortId,
       "cfprDcxVcBorderSlotId": cfprDcxVcBorderSlotId,
       "cfprDcxVcBorderVfcId": cfprDcxVcBorderVfcId,
       "cfprDcxVcCdp": cfprDcxVcCdp,
       "cfprDcxVcCookie": cfprDcxVcCookie,
       "cfprDcxVcCos": cfprDcxVcCos,
       "cfprDcxVcDerivedFromId": cfprDcxVcDerivedFromId,
       "cfprDcxVcEncap": cfprDcxVcEncap,
       "cfprDcxVcFcoeId": cfprDcxVcFcoeId,
       "cfprDcxVcFltAggr": cfprDcxVcFltAggr,
       "cfprDcxVcForgeMac": cfprDcxVcForgeMac,
       "cfprDcxVcId": cfprDcxVcId,
       "cfprDcxVcInstType": cfprDcxVcInstType,
       "cfprDcxVcLc": cfprDcxVcLc,
       "cfprDcxVcLinkState": cfprDcxVcLinkState,
       "cfprDcxVcLocale": cfprDcxVcLocale,
       "cfprDcxVcMacRegisterMode": cfprDcxVcMacRegisterMode,
       "cfprDcxVcMonTrafDir": cfprDcxVcMonTrafDir,
       "cfprDcxVcName": cfprDcxVcName,
       "cfprDcxVcOperBorderAggrPortId": cfprDcxVcOperBorderAggrPortId,
       "cfprDcxVcOperBorderPortId": cfprDcxVcOperBorderPortId,
       "cfprDcxVcOperBorderSlotId": cfprDcxVcOperBorderSlotId,
       "cfprDcxVcOperState": cfprDcxVcOperState,
       "cfprDcxVcPeerId": cfprDcxVcPeerId,
       "cfprDcxVcProtState": cfprDcxVcProtState,
       "cfprDcxVcQosPolicyDn": cfprDcxVcQosPolicyDn,
       "cfprDcxVcQosPolicyId": cfprDcxVcQosPolicyId,
       "cfprDcxVcRole": cfprDcxVcRole,
       "cfprDcxVcState": cfprDcxVcState,
       "cfprDcxVcStateQual": cfprDcxVcStateQual,
       "cfprDcxVcSwitchId": cfprDcxVcSwitchId,
       "cfprDcxVcTag": cfprDcxVcTag,
       "cfprDcxVcTransport": cfprDcxVcTransport,
       "cfprDcxVcType": cfprDcxVcType,
       "cfprDcxVcUplinkFailAction": cfprDcxVcUplinkFailAction,
       "cfprDcxVcVnic": cfprDcxVcVnic,
       "cfprDcxVcServiceState": cfprDcxVcServiceState,
       "cfprDcxVifEpTable": cfprDcxVifEpTable,
       "cfprDcxVifEpEntry": cfprDcxVifEpEntry,
       "cfprDcxVifEpInstanceId": cfprDcxVifEpInstanceId,
       "cfprDcxVifEpDn": cfprDcxVifEpDn,
       "cfprDcxVifEpRn": cfprDcxVifEpRn,
       "cfprDcxVifEpId": cfprDcxVifEpId}
)
