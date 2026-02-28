# SNMP MIB module (CISCO-FIREPOWER-PCI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-PCI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:27:07 2026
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

(CfprEquipmentDiscoveryState,
 CfprEquipmentOperability,
 CfprEquipmentPowerState,
 CfprEquipmentPresence,
 CfprEquipmentSensorThresholdStatus,
 CfprPciEquipSlotId) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprEquipmentDiscoveryState",
    "CfprEquipmentOperability",
    "CfprEquipmentPowerState",
    "CfprEquipmentPresence",
    "CfprEquipmentSensorThresholdStatus",
    "CfprPciEquipSlotId")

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

cfprPciObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60)
)
if mibBuilder.loadTexts:
    cfprPciObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprPciObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprPciObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprPciObjects.setDescription("MIB representation of the Cisco Firepower PCI management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprPciEquipSlotTable_Object = MibTable
cfprPciEquipSlotTable = _CfprPciEquipSlotTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1)
)
if mibBuilder.loadTexts:
    cfprPciEquipSlotTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotTable.setDescription("Cisco Firepower pci:EquipSlot managed object table")
_CfprPciEquipSlotEntry_Object = MibTableRow
cfprPciEquipSlotEntry = _CfprPciEquipSlotEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1)
)
cfprPciEquipSlotEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PCI-MIB", "cfprPciEquipSlotInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPciEquipSlotEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotEntry.setDescription("Entry for the cfprPciEquipSlotTable table.")
_CfprPciEquipSlotInstanceId_Type = CfprManagedObjectId
_CfprPciEquipSlotInstanceId_Object = MibTableColumn
cfprPciEquipSlotInstanceId = _CfprPciEquipSlotInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 1),
    _CfprPciEquipSlotInstanceId_Type()
)
cfprPciEquipSlotInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPciEquipSlotInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPciEquipSlotDn_Type = CfprManagedObjectDn
_CfprPciEquipSlotDn_Object = MibTableColumn
cfprPciEquipSlotDn = _CfprPciEquipSlotDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 2),
    _CfprPciEquipSlotDn_Type()
)
cfprPciEquipSlotDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotDn.setDescription("Cisco Firepower pci:EquipSlot:dn managed object property")
_CfprPciEquipSlotRn_Type = SnmpAdminString
_CfprPciEquipSlotRn_Object = MibTableColumn
cfprPciEquipSlotRn = _CfprPciEquipSlotRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 3),
    _CfprPciEquipSlotRn_Type()
)
cfprPciEquipSlotRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotRn.setDescription("Cisco Firepower pci:EquipSlot:rn managed object property")
_CfprPciEquipSlotControllerReported_Type = SnmpAdminString
_CfprPciEquipSlotControllerReported_Object = MibTableColumn
cfprPciEquipSlotControllerReported = _CfprPciEquipSlotControllerReported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 4),
    _CfprPciEquipSlotControllerReported_Type()
)
cfprPciEquipSlotControllerReported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotControllerReported.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotControllerReported.setDescription("Cisco Firepower pci:EquipSlot:controllerReported managed object property")
_CfprPciEquipSlotDiscoveryState_Type = CfprEquipmentDiscoveryState
_CfprPciEquipSlotDiscoveryState_Object = MibTableColumn
cfprPciEquipSlotDiscoveryState = _CfprPciEquipSlotDiscoveryState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 5),
    _CfprPciEquipSlotDiscoveryState_Type()
)
cfprPciEquipSlotDiscoveryState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotDiscoveryState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotDiscoveryState.setDescription("Cisco Firepower pci:EquipSlot:discoveryState managed object property")
_CfprPciEquipSlotFltAggr_Type = Unsigned64
_CfprPciEquipSlotFltAggr_Object = MibTableColumn
cfprPciEquipSlotFltAggr = _CfprPciEquipSlotFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 6),
    _CfprPciEquipSlotFltAggr_Type()
)
cfprPciEquipSlotFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotFltAggr.setDescription("Cisco Firepower pci:EquipSlot:fltAggr managed object property")
_CfprPciEquipSlotHostReported_Type = SnmpAdminString
_CfprPciEquipSlotHostReported_Object = MibTableColumn
cfprPciEquipSlotHostReported = _CfprPciEquipSlotHostReported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 7),
    _CfprPciEquipSlotHostReported_Type()
)
cfprPciEquipSlotHostReported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotHostReported.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotHostReported.setDescription("Cisco Firepower pci:EquipSlot:hostReported managed object property")
_CfprPciEquipSlotId_Type = CfprPciEquipSlotId
_CfprPciEquipSlotId_Object = MibTableColumn
cfprPciEquipSlotId = _CfprPciEquipSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 8),
    _CfprPciEquipSlotId_Type()
)
cfprPciEquipSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotId.setDescription("Cisco Firepower pci:EquipSlot:id managed object property")
_CfprPciEquipSlotMacLeft_Type = MacAddress
_CfprPciEquipSlotMacLeft_Object = MibTableColumn
cfprPciEquipSlotMacLeft = _CfprPciEquipSlotMacLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 9),
    _CfprPciEquipSlotMacLeft_Type()
)
cfprPciEquipSlotMacLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotMacLeft.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotMacLeft.setDescription("Cisco Firepower pci:EquipSlot:macLeft managed object property")
_CfprPciEquipSlotMacRight_Type = MacAddress
_CfprPciEquipSlotMacRight_Object = MibTableColumn
cfprPciEquipSlotMacRight = _CfprPciEquipSlotMacRight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 10),
    _CfprPciEquipSlotMacRight_Type()
)
cfprPciEquipSlotMacRight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotMacRight.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotMacRight.setDescription("Cisco Firepower pci:EquipSlot:macRight managed object property")
_CfprPciEquipSlotModel_Type = SnmpAdminString
_CfprPciEquipSlotModel_Object = MibTableColumn
cfprPciEquipSlotModel = _CfprPciEquipSlotModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 11),
    _CfprPciEquipSlotModel_Type()
)
cfprPciEquipSlotModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotModel.setDescription("Cisco Firepower pci:EquipSlot:model managed object property")
_CfprPciEquipSlotRevision_Type = SnmpAdminString
_CfprPciEquipSlotRevision_Object = MibTableColumn
cfprPciEquipSlotRevision = _CfprPciEquipSlotRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 12),
    _CfprPciEquipSlotRevision_Type()
)
cfprPciEquipSlotRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotRevision.setDescription("Cisco Firepower pci:EquipSlot:revision managed object property")
_CfprPciEquipSlotSerial_Type = SnmpAdminString
_CfprPciEquipSlotSerial_Object = MibTableColumn
cfprPciEquipSlotSerial = _CfprPciEquipSlotSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 13),
    _CfprPciEquipSlotSerial_Type()
)
cfprPciEquipSlotSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotSerial.setDescription("Cisco Firepower pci:EquipSlot:serial managed object property")
_CfprPciEquipSlotSmbiosId_Type = Gauge32
_CfprPciEquipSlotSmbiosId_Object = MibTableColumn
cfprPciEquipSlotSmbiosId = _CfprPciEquipSlotSmbiosId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 14),
    _CfprPciEquipSlotSmbiosId_Type()
)
cfprPciEquipSlotSmbiosId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotSmbiosId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotSmbiosId.setDescription("Cisco Firepower pci:EquipSlot:smbiosId managed object property")
_CfprPciEquipSlotVendor_Type = SnmpAdminString
_CfprPciEquipSlotVendor_Object = MibTableColumn
cfprPciEquipSlotVendor = _CfprPciEquipSlotVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 1, 1, 15),
    _CfprPciEquipSlotVendor_Type()
)
cfprPciEquipSlotVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciEquipSlotVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciEquipSlotVendor.setDescription("Cisco Firepower pci:EquipSlot:vendor managed object property")
_CfprPciUnitTable_Object = MibTable
cfprPciUnitTable = _CfprPciUnitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2)
)
if mibBuilder.loadTexts:
    cfprPciUnitTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitTable.setDescription("Cisco Firepower pci:Unit managed object table")
_CfprPciUnitEntry_Object = MibTableRow
cfprPciUnitEntry = _CfprPciUnitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1)
)
cfprPciUnitEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PCI-MIB", "cfprPciUnitInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPciUnitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitEntry.setDescription("Entry for the cfprPciUnitTable table.")
_CfprPciUnitInstanceId_Type = CfprManagedObjectId
_CfprPciUnitInstanceId_Object = MibTableColumn
cfprPciUnitInstanceId = _CfprPciUnitInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 1),
    _CfprPciUnitInstanceId_Type()
)
cfprPciUnitInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPciUnitInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPciUnitDn_Type = CfprManagedObjectDn
_CfprPciUnitDn_Object = MibTableColumn
cfprPciUnitDn = _CfprPciUnitDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 2),
    _CfprPciUnitDn_Type()
)
cfprPciUnitDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitDn.setDescription("Cisco Firepower pci:Unit:dn managed object property")
_CfprPciUnitRn_Type = SnmpAdminString
_CfprPciUnitRn_Object = MibTableColumn
cfprPciUnitRn = _CfprPciUnitRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 3),
    _CfprPciUnitRn_Type()
)
cfprPciUnitRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitRn.setDescription("Cisco Firepower pci:Unit:rn managed object property")
_CfprPciUnitId_Type = Gauge32
_CfprPciUnitId_Object = MibTableColumn
cfprPciUnitId = _CfprPciUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 4),
    _CfprPciUnitId_Type()
)
cfprPciUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitId.setDescription("Cisco Firepower pci:Unit:id managed object property")
_CfprPciUnitLocationDn_Type = SnmpAdminString
_CfprPciUnitLocationDn_Object = MibTableColumn
cfprPciUnitLocationDn = _CfprPciUnitLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 5),
    _CfprPciUnitLocationDn_Type()
)
cfprPciUnitLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitLocationDn.setDescription("Cisco Firepower pci:Unit:locationDn managed object property")
_CfprPciUnitModel_Type = SnmpAdminString
_CfprPciUnitModel_Object = MibTableColumn
cfprPciUnitModel = _CfprPciUnitModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 6),
    _CfprPciUnitModel_Type()
)
cfprPciUnitModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitModel.setDescription("Cisco Firepower pci:Unit:model managed object property")
_CfprPciUnitOperQualifierReason_Type = SnmpAdminString
_CfprPciUnitOperQualifierReason_Object = MibTableColumn
cfprPciUnitOperQualifierReason = _CfprPciUnitOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 7),
    _CfprPciUnitOperQualifierReason_Type()
)
cfprPciUnitOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitOperQualifierReason.setDescription("Cisco Firepower pci:Unit:operQualifierReason managed object property")
_CfprPciUnitOperState_Type = CfprEquipmentOperability
_CfprPciUnitOperState_Object = MibTableColumn
cfprPciUnitOperState = _CfprPciUnitOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 8),
    _CfprPciUnitOperState_Type()
)
cfprPciUnitOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitOperState.setDescription("Cisco Firepower pci:Unit:operState managed object property")
_CfprPciUnitOperability_Type = CfprEquipmentOperability
_CfprPciUnitOperability_Object = MibTableColumn
cfprPciUnitOperability = _CfprPciUnitOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 9),
    _CfprPciUnitOperability_Type()
)
cfprPciUnitOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitOperability.setDescription("Cisco Firepower pci:Unit:operability managed object property")
_CfprPciUnitPciAddr_Type = SnmpAdminString
_CfprPciUnitPciAddr_Object = MibTableColumn
cfprPciUnitPciAddr = _CfprPciUnitPciAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 10),
    _CfprPciUnitPciAddr_Type()
)
cfprPciUnitPciAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitPciAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitPciAddr.setDescription("Cisco Firepower pci:Unit:pciAddr managed object property")
_CfprPciUnitPciSlot_Type = SnmpAdminString
_CfprPciUnitPciSlot_Object = MibTableColumn
cfprPciUnitPciSlot = _CfprPciUnitPciSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 11),
    _CfprPciUnitPciSlot_Type()
)
cfprPciUnitPciSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitPciSlot.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitPciSlot.setDescription("Cisco Firepower pci:Unit:pciSlot managed object property")
_CfprPciUnitPerf_Type = CfprEquipmentSensorThresholdStatus
_CfprPciUnitPerf_Object = MibTableColumn
cfprPciUnitPerf = _CfprPciUnitPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 12),
    _CfprPciUnitPerf_Type()
)
cfprPciUnitPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitPerf.setDescription("Cisco Firepower pci:Unit:perf managed object property")
_CfprPciUnitPower_Type = CfprEquipmentPowerState
_CfprPciUnitPower_Object = MibTableColumn
cfprPciUnitPower = _CfprPciUnitPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 13),
    _CfprPciUnitPower_Type()
)
cfprPciUnitPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitPower.setDescription("Cisco Firepower pci:Unit:power managed object property")
_CfprPciUnitPresence_Type = CfprEquipmentPresence
_CfprPciUnitPresence_Object = MibTableColumn
cfprPciUnitPresence = _CfprPciUnitPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 14),
    _CfprPciUnitPresence_Type()
)
cfprPciUnitPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitPresence.setDescription("Cisco Firepower pci:Unit:presence managed object property")
_CfprPciUnitRevision_Type = SnmpAdminString
_CfprPciUnitRevision_Object = MibTableColumn
cfprPciUnitRevision = _CfprPciUnitRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 15),
    _CfprPciUnitRevision_Type()
)
cfprPciUnitRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitRevision.setDescription("Cisco Firepower pci:Unit:revision managed object property")
_CfprPciUnitSerial_Type = SnmpAdminString
_CfprPciUnitSerial_Object = MibTableColumn
cfprPciUnitSerial = _CfprPciUnitSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 16),
    _CfprPciUnitSerial_Type()
)
cfprPciUnitSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitSerial.setDescription("Cisco Firepower pci:Unit:serial managed object property")
_CfprPciUnitThermal_Type = CfprEquipmentSensorThresholdStatus
_CfprPciUnitThermal_Object = MibTableColumn
cfprPciUnitThermal = _CfprPciUnitThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 17),
    _CfprPciUnitThermal_Type()
)
cfprPciUnitThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitThermal.setDescription("Cisco Firepower pci:Unit:thermal managed object property")
_CfprPciUnitVendor_Type = SnmpAdminString
_CfprPciUnitVendor_Object = MibTableColumn
cfprPciUnitVendor = _CfprPciUnitVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 18),
    _CfprPciUnitVendor_Type()
)
cfprPciUnitVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitVendor.setDescription("Cisco Firepower pci:Unit:vendor managed object property")
_CfprPciUnitVoltage_Type = CfprEquipmentSensorThresholdStatus
_CfprPciUnitVoltage_Object = MibTableColumn
cfprPciUnitVoltage = _CfprPciUnitVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 60, 2, 1, 19),
    _CfprPciUnitVoltage_Type()
)
cfprPciUnitVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPciUnitVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprPciUnitVoltage.setDescription("Cisco Firepower pci:Unit:voltage managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-PCI-MIB",
    **{"cfprPciObjects": cfprPciObjects,
       "cfprPciEquipSlotTable": cfprPciEquipSlotTable,
       "cfprPciEquipSlotEntry": cfprPciEquipSlotEntry,
       "cfprPciEquipSlotInstanceId": cfprPciEquipSlotInstanceId,
       "cfprPciEquipSlotDn": cfprPciEquipSlotDn,
       "cfprPciEquipSlotRn": cfprPciEquipSlotRn,
       "cfprPciEquipSlotControllerReported": cfprPciEquipSlotControllerReported,
       "cfprPciEquipSlotDiscoveryState": cfprPciEquipSlotDiscoveryState,
       "cfprPciEquipSlotFltAggr": cfprPciEquipSlotFltAggr,
       "cfprPciEquipSlotHostReported": cfprPciEquipSlotHostReported,
       "cfprPciEquipSlotId": cfprPciEquipSlotId,
       "cfprPciEquipSlotMacLeft": cfprPciEquipSlotMacLeft,
       "cfprPciEquipSlotMacRight": cfprPciEquipSlotMacRight,
       "cfprPciEquipSlotModel": cfprPciEquipSlotModel,
       "cfprPciEquipSlotRevision": cfprPciEquipSlotRevision,
       "cfprPciEquipSlotSerial": cfprPciEquipSlotSerial,
       "cfprPciEquipSlotSmbiosId": cfprPciEquipSlotSmbiosId,
       "cfprPciEquipSlotVendor": cfprPciEquipSlotVendor,
       "cfprPciUnitTable": cfprPciUnitTable,
       "cfprPciUnitEntry": cfprPciUnitEntry,
       "cfprPciUnitInstanceId": cfprPciUnitInstanceId,
       "cfprPciUnitDn": cfprPciUnitDn,
       "cfprPciUnitRn": cfprPciUnitRn,
       "cfprPciUnitId": cfprPciUnitId,
       "cfprPciUnitLocationDn": cfprPciUnitLocationDn,
       "cfprPciUnitModel": cfprPciUnitModel,
       "cfprPciUnitOperQualifierReason": cfprPciUnitOperQualifierReason,
       "cfprPciUnitOperState": cfprPciUnitOperState,
       "cfprPciUnitOperability": cfprPciUnitOperability,
       "cfprPciUnitPciAddr": cfprPciUnitPciAddr,
       "cfprPciUnitPciSlot": cfprPciUnitPciSlot,
       "cfprPciUnitPerf": cfprPciUnitPerf,
       "cfprPciUnitPower": cfprPciUnitPower,
       "cfprPciUnitPresence": cfprPciUnitPresence,
       "cfprPciUnitRevision": cfprPciUnitRevision,
       "cfprPciUnitSerial": cfprPciUnitSerial,
       "cfprPciUnitThermal": cfprPciUnitThermal,
       "cfprPciUnitVendor": cfprPciUnitVendor,
       "cfprPciUnitVoltage": cfprPciUnitVoltage}
)
