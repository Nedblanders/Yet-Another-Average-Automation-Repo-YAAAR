# SNMP MIB module (CISCO-FIREPOWER-AP-PROC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-PROC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:22:23 2026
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

(CfprApManagedObjectDn,
 CfprApManagedObjectId,
 ciscoFirepowerApMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-MIB",
    "CfprApManagedObjectDn",
    "CfprApManagedObjectId",
    "ciscoFirepowerApMIBObjects")

(CfprApProcStatAdminState,) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApProcStatAdminState")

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

cfprApProcObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65)
)
if mibBuilder.loadTexts:
    cfprApProcObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApProcObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApProcObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApProcObjects.setDescription("MIB representation of the Cisco Firepower PROC management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApProcDoerTable_Object = MibTable
cfprApProcDoerTable = _CfprApProcDoerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1)
)
if mibBuilder.loadTexts:
    cfprApProcDoerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerTable.setDescription("Cisco Firepower proc:Doer managed object table")
_CfprApProcDoerEntry_Object = MibTableRow
cfprApProcDoerEntry = _CfprApProcDoerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1, 1)
)
cfprApProcDoerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcDoerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcDoerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerEntry.setDescription("Entry for the cfprApProcDoerTable table.")
_CfprApProcDoerInstanceId_Type = CfprApManagedObjectId
_CfprApProcDoerInstanceId_Object = MibTableColumn
cfprApProcDoerInstanceId = _CfprApProcDoerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1, 1, 1),
    _CfprApProcDoerInstanceId_Type()
)
cfprApProcDoerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcDoerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcDoerDn_Type = CfprApManagedObjectDn
_CfprApProcDoerDn_Object = MibTableColumn
cfprApProcDoerDn = _CfprApProcDoerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1, 1, 2),
    _CfprApProcDoerDn_Type()
)
cfprApProcDoerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcDoerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerDn.setDescription("Cisco Firepower proc:Doer:dn managed object property")
_CfprApProcDoerRn_Type = SnmpAdminString
_CfprApProcDoerRn_Object = MibTableColumn
cfprApProcDoerRn = _CfprApProcDoerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1, 1, 3),
    _CfprApProcDoerRn_Type()
)
cfprApProcDoerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcDoerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerRn.setDescription("Cisco Firepower proc:Doer:rn managed object property")
_CfprApProcDoerId_Type = Gauge32
_CfprApProcDoerId_Object = MibTableColumn
cfprApProcDoerId = _CfprApProcDoerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1, 1, 4),
    _CfprApProcDoerId_Type()
)
cfprApProcDoerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcDoerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerId.setDescription("Cisco Firepower proc:Doer:id managed object property")
_CfprApProcDoerName_Type = SnmpAdminString
_CfprApProcDoerName_Object = MibTableColumn
cfprApProcDoerName = _CfprApProcDoerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 1, 1, 5),
    _CfprApProcDoerName_Type()
)
cfprApProcDoerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcDoerName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcDoerName.setDescription("Cisco Firepower proc:Doer:name managed object property")
_CfprApProcManagerTable_Object = MibTable
cfprApProcManagerTable = _CfprApProcManagerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 2)
)
if mibBuilder.loadTexts:
    cfprApProcManagerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcManagerTable.setDescription("Cisco Firepower proc:Manager managed object table")
_CfprApProcManagerEntry_Object = MibTableRow
cfprApProcManagerEntry = _CfprApProcManagerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 2, 1)
)
cfprApProcManagerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcManagerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcManagerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcManagerEntry.setDescription("Entry for the cfprApProcManagerTable table.")
_CfprApProcManagerInstanceId_Type = CfprApManagedObjectId
_CfprApProcManagerInstanceId_Object = MibTableColumn
cfprApProcManagerInstanceId = _CfprApProcManagerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 2, 1, 1),
    _CfprApProcManagerInstanceId_Type()
)
cfprApProcManagerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcManagerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcManagerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcManagerDn_Type = CfprApManagedObjectDn
_CfprApProcManagerDn_Object = MibTableColumn
cfprApProcManagerDn = _CfprApProcManagerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 2, 1, 2),
    _CfprApProcManagerDn_Type()
)
cfprApProcManagerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcManagerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcManagerDn.setDescription("Cisco Firepower proc:Manager:dn managed object property")
_CfprApProcManagerRn_Type = SnmpAdminString
_CfprApProcManagerRn_Object = MibTableColumn
cfprApProcManagerRn = _CfprApProcManagerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 2, 1, 3),
    _CfprApProcManagerRn_Type()
)
cfprApProcManagerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcManagerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcManagerRn.setDescription("Cisco Firepower proc:Manager:rn managed object property")
_CfprApProcPrtTable_Object = MibTable
cfprApProcPrtTable = _CfprApProcPrtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3)
)
if mibBuilder.loadTexts:
    cfprApProcPrtTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtTable.setDescription("Cisco Firepower proc:Prt managed object table")
_CfprApProcPrtEntry_Object = MibTableRow
cfprApProcPrtEntry = _CfprApProcPrtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3, 1)
)
cfprApProcPrtEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcPrtInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcPrtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtEntry.setDescription("Entry for the cfprApProcPrtTable table.")
_CfprApProcPrtInstanceId_Type = CfprApManagedObjectId
_CfprApProcPrtInstanceId_Object = MibTableColumn
cfprApProcPrtInstanceId = _CfprApProcPrtInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3, 1, 1),
    _CfprApProcPrtInstanceId_Type()
)
cfprApProcPrtInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcPrtInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcPrtDn_Type = CfprApManagedObjectDn
_CfprApProcPrtDn_Object = MibTableColumn
cfprApProcPrtDn = _CfprApProcPrtDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3, 1, 2),
    _CfprApProcPrtDn_Type()
)
cfprApProcPrtDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtDn.setDescription("Cisco Firepower proc:Prt:dn managed object property")
_CfprApProcPrtRn_Type = SnmpAdminString
_CfprApProcPrtRn_Object = MibTableColumn
cfprApProcPrtRn = _CfprApProcPrtRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3, 1, 3),
    _CfprApProcPrtRn_Type()
)
cfprApProcPrtRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtRn.setDescription("Cisco Firepower proc:Prt:rn managed object property")
_CfprApProcPrtId_Type = Gauge32
_CfprApProcPrtId_Object = MibTableColumn
cfprApProcPrtId = _CfprApProcPrtId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3, 1, 4),
    _CfprApProcPrtId_Type()
)
cfprApProcPrtId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtId.setDescription("Cisco Firepower proc:Prt:id managed object property")
_CfprApProcPrtName_Type = SnmpAdminString
_CfprApProcPrtName_Object = MibTableColumn
cfprApProcPrtName = _CfprApProcPrtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 3, 1, 5),
    _CfprApProcPrtName_Type()
)
cfprApProcPrtName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtName.setDescription("Cisco Firepower proc:Prt:name managed object property")
_CfprApProcPrtCountsTable_Object = MibTable
cfprApProcPrtCountsTable = _CfprApProcPrtCountsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4)
)
if mibBuilder.loadTexts:
    cfprApProcPrtCountsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsTable.setDescription("Cisco Firepower proc:PrtCounts managed object table")
_CfprApProcPrtCountsEntry_Object = MibTableRow
cfprApProcPrtCountsEntry = _CfprApProcPrtCountsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1)
)
cfprApProcPrtCountsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcPrtCountsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcPrtCountsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsEntry.setDescription("Entry for the cfprApProcPrtCountsTable table.")
_CfprApProcPrtCountsInstanceId_Type = CfprApManagedObjectId
_CfprApProcPrtCountsInstanceId_Object = MibTableColumn
cfprApProcPrtCountsInstanceId = _CfprApProcPrtCountsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 1),
    _CfprApProcPrtCountsInstanceId_Type()
)
cfprApProcPrtCountsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcPrtCountsDn_Type = CfprApManagedObjectDn
_CfprApProcPrtCountsDn_Object = MibTableColumn
cfprApProcPrtCountsDn = _CfprApProcPrtCountsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 2),
    _CfprApProcPrtCountsDn_Type()
)
cfprApProcPrtCountsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsDn.setDescription("Cisco Firepower proc:PrtCounts:dn managed object property")
_CfprApProcPrtCountsRn_Type = SnmpAdminString
_CfprApProcPrtCountsRn_Object = MibTableColumn
cfprApProcPrtCountsRn = _CfprApProcPrtCountsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 3),
    _CfprApProcPrtCountsRn_Type()
)
cfprApProcPrtCountsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsRn.setDescription("Cisco Firepower proc:PrtCounts:rn managed object property")
_CfprApProcPrtCountsCachenospc_Type = Gauge32
_CfprApProcPrtCountsCachenospc_Object = MibTableColumn
cfprApProcPrtCountsCachenospc = _CfprApProcPrtCountsCachenospc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 4),
    _CfprApProcPrtCountsCachenospc_Type()
)
cfprApProcPrtCountsCachenospc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsCachenospc.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsCachenospc.setDescription("Cisco Firepower proc:PrtCounts:cachenospc managed object property")
_CfprApProcPrtCountsDbtxs_Type = Gauge32
_CfprApProcPrtCountsDbtxs_Object = MibTableColumn
cfprApProcPrtCountsDbtxs = _CfprApProcPrtCountsDbtxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 5),
    _CfprApProcPrtCountsDbtxs_Type()
)
cfprApProcPrtCountsDbtxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsDbtxs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsDbtxs.setDescription("Cisco Firepower proc:PrtCounts:dbtxs managed object property")
_CfprApProcPrtCountsLargetxs_Type = Gauge32
_CfprApProcPrtCountsLargetxs_Object = MibTableColumn
cfprApProcPrtCountsLargetxs = _CfprApProcPrtCountsLargetxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 6),
    _CfprApProcPrtCountsLargetxs_Type()
)
cfprApProcPrtCountsLargetxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsLargetxs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsLargetxs.setDescription("Cisco Firepower proc:PrtCounts:largetxs managed object property")
_CfprApProcPrtCountsPersistTime_Type = Unsigned64
_CfprApProcPrtCountsPersistTime_Object = MibTableColumn
cfprApProcPrtCountsPersistTime = _CfprApProcPrtCountsPersistTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 7),
    _CfprApProcPrtCountsPersistTime_Type()
)
cfprApProcPrtCountsPersistTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsPersistTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsPersistTime.setDescription("Cisco Firepower proc:PrtCounts:persistTime managed object property")
_CfprApProcPrtCountsTotal_Type = Gauge32
_CfprApProcPrtCountsTotal_Object = MibTableColumn
cfprApProcPrtCountsTotal = _CfprApProcPrtCountsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 4, 1, 8),
    _CfprApProcPrtCountsTotal_Type()
)
cfprApProcPrtCountsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcPrtCountsTotal.setDescription("Cisco Firepower proc:PrtCounts:total managed object property")
_CfprApProcStimulusCountsTable_Object = MibTable
cfprApProcStimulusCountsTable = _CfprApProcStimulusCountsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5)
)
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsTable.setDescription("Cisco Firepower proc:StimulusCounts managed object table")
_CfprApProcStimulusCountsEntry_Object = MibTableRow
cfprApProcStimulusCountsEntry = _CfprApProcStimulusCountsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1)
)
cfprApProcStimulusCountsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcStimulusCountsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsEntry.setDescription("Entry for the cfprApProcStimulusCountsTable table.")
_CfprApProcStimulusCountsInstanceId_Type = CfprApManagedObjectId
_CfprApProcStimulusCountsInstanceId_Object = MibTableColumn
cfprApProcStimulusCountsInstanceId = _CfprApProcStimulusCountsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 1),
    _CfprApProcStimulusCountsInstanceId_Type()
)
cfprApProcStimulusCountsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcStimulusCountsDn_Type = CfprApManagedObjectDn
_CfprApProcStimulusCountsDn_Object = MibTableColumn
cfprApProcStimulusCountsDn = _CfprApProcStimulusCountsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 2),
    _CfprApProcStimulusCountsDn_Type()
)
cfprApProcStimulusCountsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsDn.setDescription("Cisco Firepower proc:StimulusCounts:dn managed object property")
_CfprApProcStimulusCountsRn_Type = SnmpAdminString
_CfprApProcStimulusCountsRn_Object = MibTableColumn
cfprApProcStimulusCountsRn = _CfprApProcStimulusCountsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 3),
    _CfprApProcStimulusCountsRn_Type()
)
cfprApProcStimulusCountsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsRn.setDescription("Cisco Firepower proc:StimulusCounts:rn managed object property")
_CfprApProcStimulusCountsAdminState_Type = CfprApProcStatAdminState
_CfprApProcStimulusCountsAdminState_Object = MibTableColumn
cfprApProcStimulusCountsAdminState = _CfprApProcStimulusCountsAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 4),
    _CfprApProcStimulusCountsAdminState_Type()
)
cfprApProcStimulusCountsAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsAdminState.setDescription("Cisco Firepower proc:StimulusCounts:adminState managed object property")
_CfprApProcStimulusCountsBulked_Type = Gauge32
_CfprApProcStimulusCountsBulked_Object = MibTableColumn
cfprApProcStimulusCountsBulked = _CfprApProcStimulusCountsBulked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 5),
    _CfprApProcStimulusCountsBulked_Type()
)
cfprApProcStimulusCountsBulked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsBulked.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsBulked.setDescription("Cisco Firepower proc:StimulusCounts:bulked managed object property")
_CfprApProcStimulusCountsFailed_Type = Gauge32
_CfprApProcStimulusCountsFailed_Object = MibTableColumn
cfprApProcStimulusCountsFailed = _CfprApProcStimulusCountsFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 6),
    _CfprApProcStimulusCountsFailed_Type()
)
cfprApProcStimulusCountsFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsFailed.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsFailed.setDescription("Cisco Firepower proc:StimulusCounts:failed managed object property")
_CfprApProcStimulusCountsRetried_Type = Gauge32
_CfprApProcStimulusCountsRetried_Object = MibTableColumn
cfprApProcStimulusCountsRetried = _CfprApProcStimulusCountsRetried_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 7),
    _CfprApProcStimulusCountsRetried_Type()
)
cfprApProcStimulusCountsRetried.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsRetried.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsRetried.setDescription("Cisco Firepower proc:StimulusCounts:retried managed object property")
_CfprApProcStimulusCountsSingleton_Type = Gauge32
_CfprApProcStimulusCountsSingleton_Object = MibTableColumn
cfprApProcStimulusCountsSingleton = _CfprApProcStimulusCountsSingleton_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 8),
    _CfprApProcStimulusCountsSingleton_Type()
)
cfprApProcStimulusCountsSingleton.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsSingleton.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsSingleton.setDescription("Cisco Firepower proc:StimulusCounts:singleton managed object property")
_CfprApProcStimulusCountsSuccessfull_Type = Gauge32
_CfprApProcStimulusCountsSuccessfull_Object = MibTableColumn
cfprApProcStimulusCountsSuccessfull = _CfprApProcStimulusCountsSuccessfull_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 9),
    _CfprApProcStimulusCountsSuccessfull_Type()
)
cfprApProcStimulusCountsSuccessfull.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsSuccessfull.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsSuccessfull.setDescription("Cisco Firepower proc:StimulusCounts:successfull managed object property")
_CfprApProcStimulusCountsTotal_Type = Gauge32
_CfprApProcStimulusCountsTotal_Object = MibTableColumn
cfprApProcStimulusCountsTotal = _CfprApProcStimulusCountsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 5, 1, 10),
    _CfprApProcStimulusCountsTotal_Type()
)
cfprApProcStimulusCountsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcStimulusCountsTotal.setDescription("Cisco Firepower proc:StimulusCounts:total managed object property")
_CfprApProcSvcTable_Object = MibTable
cfprApProcSvcTable = _CfprApProcSvcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6)
)
if mibBuilder.loadTexts:
    cfprApProcSvcTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcTable.setDescription("Cisco Firepower proc:Svc managed object table")
_CfprApProcSvcEntry_Object = MibTableRow
cfprApProcSvcEntry = _CfprApProcSvcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6, 1)
)
cfprApProcSvcEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcSvcInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcSvcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcEntry.setDescription("Entry for the cfprApProcSvcTable table.")
_CfprApProcSvcInstanceId_Type = CfprApManagedObjectId
_CfprApProcSvcInstanceId_Object = MibTableColumn
cfprApProcSvcInstanceId = _CfprApProcSvcInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6, 1, 1),
    _CfprApProcSvcInstanceId_Type()
)
cfprApProcSvcInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcSvcInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcSvcDn_Type = CfprApManagedObjectDn
_CfprApProcSvcDn_Object = MibTableColumn
cfprApProcSvcDn = _CfprApProcSvcDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6, 1, 2),
    _CfprApProcSvcDn_Type()
)
cfprApProcSvcDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcSvcDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcDn.setDescription("Cisco Firepower proc:Svc:dn managed object property")
_CfprApProcSvcRn_Type = SnmpAdminString
_CfprApProcSvcRn_Object = MibTableColumn
cfprApProcSvcRn = _CfprApProcSvcRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6, 1, 3),
    _CfprApProcSvcRn_Type()
)
cfprApProcSvcRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcSvcRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcRn.setDescription("Cisco Firepower proc:Svc:rn managed object property")
_CfprApProcSvcId_Type = Gauge32
_CfprApProcSvcId_Object = MibTableColumn
cfprApProcSvcId = _CfprApProcSvcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6, 1, 4),
    _CfprApProcSvcId_Type()
)
cfprApProcSvcId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcSvcId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcId.setDescription("Cisco Firepower proc:Svc:id managed object property")
_CfprApProcSvcName_Type = SnmpAdminString
_CfprApProcSvcName_Object = MibTableColumn
cfprApProcSvcName = _CfprApProcSvcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 6, 1, 5),
    _CfprApProcSvcName_Type()
)
cfprApProcSvcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcSvcName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcSvcName.setDescription("Cisco Firepower proc:Svc:name managed object property")
_CfprApProcTxCountsTable_Object = MibTable
cfprApProcTxCountsTable = _CfprApProcTxCountsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7)
)
if mibBuilder.loadTexts:
    cfprApProcTxCountsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsTable.setDescription("Cisco Firepower proc:TxCounts managed object table")
_CfprApProcTxCountsEntry_Object = MibTableRow
cfprApProcTxCountsEntry = _CfprApProcTxCountsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1)
)
cfprApProcTxCountsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PROC-MIB", "cfprApProcTxCountsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApProcTxCountsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsEntry.setDescription("Entry for the cfprApProcTxCountsTable table.")
_CfprApProcTxCountsInstanceId_Type = CfprApManagedObjectId
_CfprApProcTxCountsInstanceId_Object = MibTableColumn
cfprApProcTxCountsInstanceId = _CfprApProcTxCountsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 1),
    _CfprApProcTxCountsInstanceId_Type()
)
cfprApProcTxCountsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApProcTxCountsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApProcTxCountsDn_Type = CfprApManagedObjectDn
_CfprApProcTxCountsDn_Object = MibTableColumn
cfprApProcTxCountsDn = _CfprApProcTxCountsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 2),
    _CfprApProcTxCountsDn_Type()
)
cfprApProcTxCountsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsDn.setDescription("Cisco Firepower proc:TxCounts:dn managed object property")
_CfprApProcTxCountsRn_Type = SnmpAdminString
_CfprApProcTxCountsRn_Object = MibTableColumn
cfprApProcTxCountsRn = _CfprApProcTxCountsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 3),
    _CfprApProcTxCountsRn_Type()
)
cfprApProcTxCountsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsRn.setDescription("Cisco Firepower proc:TxCounts:rn managed object property")
_CfprApProcTxCountsAdminState_Type = CfprApProcStatAdminState
_CfprApProcTxCountsAdminState_Object = MibTableColumn
cfprApProcTxCountsAdminState = _CfprApProcTxCountsAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 4),
    _CfprApProcTxCountsAdminState_Type()
)
cfprApProcTxCountsAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsAdminState.setDescription("Cisco Firepower proc:TxCounts:adminState managed object property")
_CfprApProcTxCountsBulked_Type = Gauge32
_CfprApProcTxCountsBulked_Object = MibTableColumn
cfprApProcTxCountsBulked = _CfprApProcTxCountsBulked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 5),
    _CfprApProcTxCountsBulked_Type()
)
cfprApProcTxCountsBulked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsBulked.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsBulked.setDescription("Cisco Firepower proc:TxCounts:bulked managed object property")
_CfprApProcTxCountsFailed_Type = Gauge32
_CfprApProcTxCountsFailed_Object = MibTableColumn
cfprApProcTxCountsFailed = _CfprApProcTxCountsFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 6),
    _CfprApProcTxCountsFailed_Type()
)
cfprApProcTxCountsFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsFailed.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsFailed.setDescription("Cisco Firepower proc:TxCounts:failed managed object property")
_CfprApProcTxCountsRetried_Type = Gauge32
_CfprApProcTxCountsRetried_Object = MibTableColumn
cfprApProcTxCountsRetried = _CfprApProcTxCountsRetried_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 7),
    _CfprApProcTxCountsRetried_Type()
)
cfprApProcTxCountsRetried.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsRetried.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsRetried.setDescription("Cisco Firepower proc:TxCounts:retried managed object property")
_CfprApProcTxCountsSingleton_Type = Gauge32
_CfprApProcTxCountsSingleton_Object = MibTableColumn
cfprApProcTxCountsSingleton = _CfprApProcTxCountsSingleton_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 8),
    _CfprApProcTxCountsSingleton_Type()
)
cfprApProcTxCountsSingleton.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsSingleton.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsSingleton.setDescription("Cisco Firepower proc:TxCounts:singleton managed object property")
_CfprApProcTxCountsSuccessfull_Type = Gauge32
_CfprApProcTxCountsSuccessfull_Object = MibTableColumn
cfprApProcTxCountsSuccessfull = _CfprApProcTxCountsSuccessfull_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 9),
    _CfprApProcTxCountsSuccessfull_Type()
)
cfprApProcTxCountsSuccessfull.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsSuccessfull.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsSuccessfull.setDescription("Cisco Firepower proc:TxCounts:successfull managed object property")
_CfprApProcTxCountsTotal_Type = Gauge32
_CfprApProcTxCountsTotal_Object = MibTableColumn
cfprApProcTxCountsTotal = _CfprApProcTxCountsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 65, 7, 1, 10),
    _CfprApProcTxCountsTotal_Type()
)
cfprApProcTxCountsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApProcTxCountsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApProcTxCountsTotal.setDescription("Cisco Firepower proc:TxCounts:total managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-PROC-MIB",
    **{"cfprApProcObjects": cfprApProcObjects,
       "cfprApProcDoerTable": cfprApProcDoerTable,
       "cfprApProcDoerEntry": cfprApProcDoerEntry,
       "cfprApProcDoerInstanceId": cfprApProcDoerInstanceId,
       "cfprApProcDoerDn": cfprApProcDoerDn,
       "cfprApProcDoerRn": cfprApProcDoerRn,
       "cfprApProcDoerId": cfprApProcDoerId,
       "cfprApProcDoerName": cfprApProcDoerName,
       "cfprApProcManagerTable": cfprApProcManagerTable,
       "cfprApProcManagerEntry": cfprApProcManagerEntry,
       "cfprApProcManagerInstanceId": cfprApProcManagerInstanceId,
       "cfprApProcManagerDn": cfprApProcManagerDn,
       "cfprApProcManagerRn": cfprApProcManagerRn,
       "cfprApProcPrtTable": cfprApProcPrtTable,
       "cfprApProcPrtEntry": cfprApProcPrtEntry,
       "cfprApProcPrtInstanceId": cfprApProcPrtInstanceId,
       "cfprApProcPrtDn": cfprApProcPrtDn,
       "cfprApProcPrtRn": cfprApProcPrtRn,
       "cfprApProcPrtId": cfprApProcPrtId,
       "cfprApProcPrtName": cfprApProcPrtName,
       "cfprApProcPrtCountsTable": cfprApProcPrtCountsTable,
       "cfprApProcPrtCountsEntry": cfprApProcPrtCountsEntry,
       "cfprApProcPrtCountsInstanceId": cfprApProcPrtCountsInstanceId,
       "cfprApProcPrtCountsDn": cfprApProcPrtCountsDn,
       "cfprApProcPrtCountsRn": cfprApProcPrtCountsRn,
       "cfprApProcPrtCountsCachenospc": cfprApProcPrtCountsCachenospc,
       "cfprApProcPrtCountsDbtxs": cfprApProcPrtCountsDbtxs,
       "cfprApProcPrtCountsLargetxs": cfprApProcPrtCountsLargetxs,
       "cfprApProcPrtCountsPersistTime": cfprApProcPrtCountsPersistTime,
       "cfprApProcPrtCountsTotal": cfprApProcPrtCountsTotal,
       "cfprApProcStimulusCountsTable": cfprApProcStimulusCountsTable,
       "cfprApProcStimulusCountsEntry": cfprApProcStimulusCountsEntry,
       "cfprApProcStimulusCountsInstanceId": cfprApProcStimulusCountsInstanceId,
       "cfprApProcStimulusCountsDn": cfprApProcStimulusCountsDn,
       "cfprApProcStimulusCountsRn": cfprApProcStimulusCountsRn,
       "cfprApProcStimulusCountsAdminState": cfprApProcStimulusCountsAdminState,
       "cfprApProcStimulusCountsBulked": cfprApProcStimulusCountsBulked,
       "cfprApProcStimulusCountsFailed": cfprApProcStimulusCountsFailed,
       "cfprApProcStimulusCountsRetried": cfprApProcStimulusCountsRetried,
       "cfprApProcStimulusCountsSingleton": cfprApProcStimulusCountsSingleton,
       "cfprApProcStimulusCountsSuccessfull": cfprApProcStimulusCountsSuccessfull,
       "cfprApProcStimulusCountsTotal": cfprApProcStimulusCountsTotal,
       "cfprApProcSvcTable": cfprApProcSvcTable,
       "cfprApProcSvcEntry": cfprApProcSvcEntry,
       "cfprApProcSvcInstanceId": cfprApProcSvcInstanceId,
       "cfprApProcSvcDn": cfprApProcSvcDn,
       "cfprApProcSvcRn": cfprApProcSvcRn,
       "cfprApProcSvcId": cfprApProcSvcId,
       "cfprApProcSvcName": cfprApProcSvcName,
       "cfprApProcTxCountsTable": cfprApProcTxCountsTable,
       "cfprApProcTxCountsEntry": cfprApProcTxCountsEntry,
       "cfprApProcTxCountsInstanceId": cfprApProcTxCountsInstanceId,
       "cfprApProcTxCountsDn": cfprApProcTxCountsDn,
       "cfprApProcTxCountsRn": cfprApProcTxCountsRn,
       "cfprApProcTxCountsAdminState": cfprApProcTxCountsAdminState,
       "cfprApProcTxCountsBulked": cfprApProcTxCountsBulked,
       "cfprApProcTxCountsFailed": cfprApProcTxCountsFailed,
       "cfprApProcTxCountsRetried": cfprApProcTxCountsRetried,
       "cfprApProcTxCountsSingleton": cfprApProcTxCountsSingleton,
       "cfprApProcTxCountsSuccessfull": cfprApProcTxCountsSuccessfull,
       "cfprApProcTxCountsTotal": cfprApProcTxCountsTotal}
)
