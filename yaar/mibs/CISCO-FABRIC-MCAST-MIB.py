# SNMP MIB module (CISCO-FABRIC-MCAST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FABRIC-MCAST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:26 2026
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

(entLogicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entLogicalIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoFabricMcastMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255)
)
if mibBuilder.loadTexts:
    ciscoFabricMcastMIB.setRevisions(
        ("2002-08-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFabricMcastMIB.setLastUpdated("200208200000Z")
if mibBuilder.loadTexts:
    ciscoFabricMcastMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFabricMcastMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-fabric@cisco.com")
if mibBuilder.loadTexts:
    ciscoFabricMcastMIB.setDescription("Fabric Multicast Resource MIB module. This MIB module is used for managing/tracking the fabric multicast resource related information. Acronyms and terms: FGID - Fabric Multicast Group Identifier. LR - Logical router.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CfmPoolIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each fabric multicast resource pool in the managed system. It is recommended that values are assigned contiguously starting from 1. The value for each resource pool must remain constant at least from one re-initialization of the entity's network management system to the next re-initialization."


# MIB Managed Objects in the order of their OIDs

_CiscoFabricMcastMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFabricMcastMIBNotifs = _CiscoFabricMcastMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 0)
)
_CiscoFabricMcastMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFabricMcastMIBObjects = _CiscoFabricMcastMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1)
)
_CfmGeneral_ObjectIdentity = ObjectIdentity
cfmGeneral = _CfmGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 1)
)
_CfmGenInfoTotalFgids_Type = Gauge32
_CfmGenInfoTotalFgids_Object = MibScalar
cfmGenInfoTotalFgids = _CfmGenInfoTotalFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 1, 1),
    _CfmGenInfoTotalFgids_Type()
)
cfmGenInfoTotalFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmGenInfoTotalFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmGenInfoTotalFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmGenInfoTotalFgids.setDescription("The total number of FGIDs resource are detected in the managed system.")
_CfmGenInfoInuseFgids_Type = Gauge32
_CfmGenInfoInuseFgids_Object = MibScalar
cfmGenInfoInuseFgids = _CfmGenInfoInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 1, 2),
    _CfmGenInfoInuseFgids_Type()
)
cfmGenInfoInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmGenInfoInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmGenInfoInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmGenInfoInuseFgids.setDescription("The current number of FGIDs that are currently in use by the managed system.")
_CfmGenInfoHighWaterInuseFgids_Type = Gauge32
_CfmGenInfoHighWaterInuseFgids_Object = MibScalar
cfmGenInfoHighWaterInuseFgids = _CfmGenInfoHighWaterInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 1, 3),
    _CfmGenInfoHighWaterInuseFgids_Type()
)
cfmGenInfoHighWaterInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmGenInfoHighWaterInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmGenInfoHighWaterInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmGenInfoHighWaterInuseFgids.setDescription("The highest number of FGIDs that was in use by all fabric multicast client applications in the managed system.")
_CfmPool_ObjectIdentity = ObjectIdentity
cfmPool = _CfmPool_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2)
)
_CfmPoolTable_Object = MibTable
cfmPoolTable = _CfmPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cfmPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolTable.setDescription("This table contains fabric multicast resource pool information.")
_CfmPoolEntry_Object = MibTableRow
cfmPoolEntry = _CfmPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1)
)
cfmPoolEntry.setIndexNames(
    (0, "CISCO-FABRIC-MCAST-MIB", "cfmPoolId"),
)
if mibBuilder.loadTexts:
    cfmPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolEntry.setDescription("The information regarding a single fabric multicast resource pool. An entry of this table is created when a fabric multicast dedicated pool related client application is registered to fabric software or the first of fabric multicast shared pool related client application is registered to fabric software. An entry of this table is removed when the the last fabric multicast client application is unregistered from the pool.")
_CfmPoolId_Type = CfmPoolIndex
_CfmPoolId_Object = MibTableColumn
cfmPoolId = _CfmPoolId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1, 1),
    _CfmPoolId_Type()
)
cfmPoolId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfmPoolId.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolId.setDescription("An index that uniquely represents a fabric multicast resource pool. This index is assigned arbitrarily by the fabric software when fabric multicast application clients register for the use of fabric multicast resource.")
_CfmPoolName_Type = SnmpAdminString
_CfmPoolName_Object = MibTableColumn
cfmPoolName = _CfmPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1, 2),
    _CfmPoolName_Type()
)
cfmPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolName.setDescription("The object to indicate FGID pool name.")


class _CfmPoolType_Type(Integer32):
    """Custom type cfmPoolType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("shared", 1),
          ("dedicated", 2))
    )


_CfmPoolType_Type.__name__ = "Integer32"
_CfmPoolType_Object = MibTableColumn
cfmPoolType = _CfmPoolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1, 3),
    _CfmPoolType_Type()
)
cfmPoolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmPoolType.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolType.setDescription("The object to indicate FGID pool type. shared(1) - the pool is shared by multiple types of FGID clients. dedicated(2) - the pool is dedicated for a specific type of client to use. The dedicated pool is normally used by a critical client to prevent processes deadlock during system initialization or restart.")
_CfmPoolTotalFgids_Type = Gauge32
_CfmPoolTotalFgids_Object = MibTableColumn
cfmPoolTotalFgids = _CfmPoolTotalFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1, 4),
    _CfmPoolTotalFgids_Type()
)
cfmPoolTotalFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmPoolTotalFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolTotalFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmPoolTotalFgids.setDescription("The total number of FGIDs in this pool. The total size might be dynamically adjusted based on the utilization of each pool or if a fabric multicast resource related entity is added or removed (e.g., add a new fabric rack or upgrade an old fabric rack to new fabric rack).")
_CfmPoolInuseFgids_Type = Gauge32
_CfmPoolInuseFgids_Object = MibTableColumn
cfmPoolInuseFgids = _CfmPoolInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1, 5),
    _CfmPoolInuseFgids_Type()
)
cfmPoolInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmPoolInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmPoolInuseFgids.setDescription("The current number of FGIDs in this pool that are currently in use by the FGID clients from one or more logical routers.")
_CfmPoolHighWaterInuseFgids_Type = Gauge32
_CfmPoolHighWaterInuseFgids_Object = MibTableColumn
cfmPoolHighWaterInuseFgids = _CfmPoolHighWaterInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 2, 1, 1, 6),
    _CfmPoolHighWaterInuseFgids_Type()
)
cfmPoolHighWaterInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmPoolHighWaterInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolHighWaterInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmPoolHighWaterInuseFgids.setDescription("The highest number of FGIDs in this pool that was in use by the FGID clients from one or more logical routers.")
_CfmLr_ObjectIdentity = ObjectIdentity
cfmLr = _CfmLr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 3)
)
_CfmLrTable_Object = MibTable
cfmLrTable = _CfmLrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cfmLrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfmLrTable.setDescription("This table contains fabric multicast resource information for a logical router.")
_CfmLrEntry_Object = MibTableRow
cfmLrEntry = _CfmLrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 3, 1, 1)
)
cfmLrEntry.setIndexNames(
    (0, "ENTITY-MIB", "entLogicalIndex"),
)
if mibBuilder.loadTexts:
    cfmLrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfmLrEntry.setDescription("The information regarding a single logical router that uses fabric multicast resource. An entry of this table is created when a logical router is created in the entLogicalTable of ENTITY-MIB and the logical router is registered for fabric multicast resource service. A logical router is identified by the value of mib-2 in entLogicalType object of ENTITY-MIB. An entry of this table is removed when the entry associated logical router is removed from entLogicalTable of ENTITY-MIB.")
_CfmLrInuseFgids_Type = Gauge32
_CfmLrInuseFgids_Object = MibTableColumn
cfmLrInuseFgids = _CfmLrInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 3, 1, 1, 1),
    _CfmLrInuseFgids_Type()
)
cfmLrInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmLrInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmLrInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmLrInuseFgids.setDescription("The current number of FGIDs that are currently in use by this logical router.")
_CfmLrHighWaterInuseFgids_Type = Gauge32
_CfmLrHighWaterInuseFgids_Object = MibTableColumn
cfmLrHighWaterInuseFgids = _CfmLrHighWaterInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 1, 3, 1, 1, 2),
    _CfmLrHighWaterInuseFgids_Type()
)
cfmLrHighWaterInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmLrHighWaterInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmLrHighWaterInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmLrHighWaterInuseFgids.setDescription("The highest number of FGIDs that was in use by this logical router.")
_CiscoFabricMcastMIBConform_ObjectIdentity = ObjectIdentity
ciscoFabricMcastMIBConform = _CiscoFabricMcastMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2)
)
_CfmMIBCompliances_ObjectIdentity = ObjectIdentity
cfmMIBCompliances = _CfmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2, 1)
)
_CfmMIBGroups_ObjectIdentity = ObjectIdentity
cfmMIBGroups = _CfmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2, 2)
)

# Managed Objects groups

cfmGenInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2, 2, 1)
)
cfmGenInfoGroup.setObjects(
      *(("CISCO-FABRIC-MCAST-MIB", "cfmGenInfoTotalFgids"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmGenInfoInuseFgids"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmGenInfoHighWaterInuseFgids"))
)
if mibBuilder.loadTexts:
    cfmGenInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfmGenInfoGroup.setDescription("A collection of objects providing the general fabric multicast resource related configuration and statistics capability.")

cfmPoolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2, 2, 2)
)
cfmPoolGroup.setObjects(
      *(("CISCO-FABRIC-MCAST-MIB", "cfmPoolName"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmPoolType"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmPoolTotalFgids"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmPoolInuseFgids"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmPoolHighWaterInuseFgids"))
)
if mibBuilder.loadTexts:
    cfmPoolGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfmPoolGroup.setDescription("A collection of objects providing information for the fabric multicast resource pools.")

cfmLrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2, 2, 3)
)
cfmLrGroup.setObjects(
      *(("CISCO-FABRIC-MCAST-MIB", "cfmLrInuseFgids"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmLrHighWaterInuseFgids"))
)
if mibBuilder.loadTexts:
    cfmLrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfmLrGroup.setDescription("A collection of objects providing information for the logical routers that use the fabric multicast resource.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cfmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 255, 2, 1, 1)
)
cfmMIBCompliance.setObjects(
      *(("CISCO-FABRIC-MCAST-MIB", "cfmGenInfoGroup"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmPoolGroup"),
        ("CISCO-FABRIC-MCAST-MIB", "cfmLrGroup"))
)
if mibBuilder.loadTexts:
    cfmMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfmMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-FABRIC-MCAST-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FABRIC-MCAST-MIB",
    **{"CfmPoolIndex": CfmPoolIndex,
       "ciscoFabricMcastMIB": ciscoFabricMcastMIB,
       "ciscoFabricMcastMIBNotifs": ciscoFabricMcastMIBNotifs,
       "ciscoFabricMcastMIBObjects": ciscoFabricMcastMIBObjects,
       "cfmGeneral": cfmGeneral,
       "cfmGenInfoTotalFgids": cfmGenInfoTotalFgids,
       "cfmGenInfoInuseFgids": cfmGenInfoInuseFgids,
       "cfmGenInfoHighWaterInuseFgids": cfmGenInfoHighWaterInuseFgids,
       "cfmPool": cfmPool,
       "cfmPoolTable": cfmPoolTable,
       "cfmPoolEntry": cfmPoolEntry,
       "cfmPoolId": cfmPoolId,
       "cfmPoolName": cfmPoolName,
       "cfmPoolType": cfmPoolType,
       "cfmPoolTotalFgids": cfmPoolTotalFgids,
       "cfmPoolInuseFgids": cfmPoolInuseFgids,
       "cfmPoolHighWaterInuseFgids": cfmPoolHighWaterInuseFgids,
       "cfmLr": cfmLr,
       "cfmLrTable": cfmLrTable,
       "cfmLrEntry": cfmLrEntry,
       "cfmLrInuseFgids": cfmLrInuseFgids,
       "cfmLrHighWaterInuseFgids": cfmLrHighWaterInuseFgids,
       "ciscoFabricMcastMIBConform": ciscoFabricMcastMIBConform,
       "cfmMIBCompliances": cfmMIBCompliances,
       "cfmMIBCompliance": cfmMIBCompliance,
       "cfmMIBGroups": cfmMIBGroups,
       "cfmGenInfoGroup": cfmGenInfoGroup,
       "cfmPoolGroup": cfmPoolGroup,
       "cfmLrGroup": cfmLrGroup}
)
