# SNMP MIB module (CISCO-ENTITY-PROVISIONING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-PROVISIONING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:34 2026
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

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoEntityProvMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139)
)
if mibBuilder.loadTexts:
    ciscoEntityProvMIB.setLastUpdated("9907082052Z")
if mibBuilder.loadTexts:
    ciscoEntityProvMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityProvMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dslam@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityProvMIB.setDescription("This MIB module defines the objects that support provisioning of 'container' class physical entities. Provisioning sets up a 'container' to hold a specified physical entity. This allows a management client to configure the specified physical entity, including all of its subordinates physical entities, before installation. Consider a network manager of a CLEC (Competitive Local Exchange Carrier) planning for the installation of the hardware necessary to support several new subscribers. This network manager wants to pre-configure the ADSL (Asymmetric Digital Subscriber Loop) modems that will support these subscribers, thereby reducing the bring-up time once they arrive. Under normal circumstances this would not be possible. However, provisioning allows the network manager to 'create' the physical entities that represent the new modems. In essence, the device simulates the installation of the new modules into the system. This has the effect of creating all conceptual rows in all the necessary tables that support the physical entity and all its subordinate physical entities (e.g., entPhysicalTable, entAliasMappingTable, and ifTable).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoEntityProvMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityProvMIBObjects = _CiscoEntityProvMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 1)
)
_CeProvContainerTable_Object = MibTable
ceProvContainerTable = _CeProvContainerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 1, 1)
)
if mibBuilder.loadTexts:
    ceProvContainerTable.setStatus("current")
if mibBuilder.loadTexts:
    ceProvContainerTable.setDescription("This table extends some entries in the entPhysicalTable (see ENTITY-MIB for further details). A entry appears in this table for a physical entity matching the following criteria: 1) Its entPhysicalClass object has a value of 'container'; 2) It can contain one (but not multiple) physical entity; and, 3) It supports provisioning.")
_CeProvContainerEntry_Object = MibTableRow
ceProvContainerEntry = _CeProvContainerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 1, 1, 1)
)
ceProvContainerEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceProvContainerEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceProvContainerEntry.setDescription("The attributes that support the provisioning of a physical entity of the 'container' class (i.e., a physical entity having an entPhysicalClass of 'container').")


class _CeProvContainerStatus_Type(Integer32):
    """Custom type ceProvContainerStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unequipped", 1),
          ("provisioned", 2),
          ("mismatched", 3),
          ("invalid", 4),
          ("equipped", 5),
          ("failed", 6))
    )


_CeProvContainerStatus_Type.__name__ = "Integer32"
_CeProvContainerStatus_Object = MibTableColumn
ceProvContainerStatus = _CeProvContainerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 1, 1, 1, 1),
    _CeProvContainerStatus_Type()
)
ceProvContainerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceProvContainerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceProvContainerStatus.setDescription("This object represents the equipment status of the container: 'unequipped' The container neither holds a physical entity, nor has it been provisioned to hold a physical entity. 'provisioned' The container does not hold a physical entity However, it has been provisioned to hold a physical entity of a particular type. This physical entity appears in the entPhysicalTable as a child of the container. 'mismatched' The container holds a valid physical entity that does not match the type of physical entity for which the container has been previously provisioned. 'invalid' The container holds a recognized physical entity that the container is not capable of supporting, or the container holds an unrecognized physical entity. 'equipped' The container holds a valid physical entity for which the container has been previously provisioned to hold. 'failed' The container holds a valid physical entity that has become totally inoperable and incapable of providing service.")
_CeProvContainerEquipped_Type = AutonomousType
_CeProvContainerEquipped_Object = MibTableColumn
ceProvContainerEquipped = _CeProvContainerEquipped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 1, 1, 1, 2),
    _CeProvContainerEquipped_Type()
)
ceProvContainerEquipped.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceProvContainerEquipped.setStatus("current")
if mibBuilder.loadTexts:
    ceProvContainerEquipped.setDescription("This object specifies the vendor type of the physical entity for which this container has been provisioned to hold. If the container has no provisioning, then the value of this object is { 0 0 }. For more information concerning 'vendor type', see the definition of the entPhysicalVendorType object in the ENTITY-MIB.")
_CeProvContainerDetected_Type = AutonomousType
_CeProvContainerDetected_Object = MibTableColumn
ceProvContainerDetected = _CeProvContainerDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 1, 1, 1, 3),
    _CeProvContainerDetected_Type()
)
ceProvContainerDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceProvContainerDetected.setStatus("current")
if mibBuilder.loadTexts:
    ceProvContainerDetected.setDescription("This object specifies the vendor type of the physical entity held by the container. If the container does not hold a physical entity, then the value of this object is { 0 0 }. For more information concerning 'vendor type', see the definition of the entPhysicalVendorType object in the ENTITY-MIB.")
_CeProvMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ceProvMIBNotificationsPrefix = _CeProvMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 2)
)
_CeProvMIBNotifications_ObjectIdentity = ObjectIdentity
ceProvMIBNotifications = _CeProvMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 2, 0)
)
_CeProvMIBConformance_ObjectIdentity = ObjectIdentity
ceProvMIBConformance = _CeProvMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 3)
)
_CeProvMIBCompliances_ObjectIdentity = ObjectIdentity
ceProvMIBCompliances = _CeProvMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 3, 1)
)
_CeProvMIBGroups_ObjectIdentity = ObjectIdentity
ceProvMIBGroups = _CeProvMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 3, 2)
)

# Managed Objects groups

ceProvContainerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 3, 2, 1)
)
ceProvContainerGroup.setObjects(
      *(("CISCO-ENTITY-PROVISIONING-MIB", "ceProvContainerStatus"),
        ("CISCO-ENTITY-PROVISIONING-MIB", "ceProvContainerEquipped"),
        ("CISCO-ENTITY-PROVISIONING-MIB", "ceProvContainerDetected"))
)
if mibBuilder.loadTexts:
    ceProvContainerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceProvContainerGroup.setDescription("A collection of attributes that support provisioning of a physical entity of the 'container' class.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ceProvMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 139, 3, 1, 1)
)
ceProvMIBCompliance.setObjects(
    ("CISCO-ENTITY-PROVISIONING-MIB", "ceProvContainerGroup")
)
if mibBuilder.loadTexts:
    ceProvMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceProvMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-ENTITY-PROVISIONING-MIB. Implementation of this MIB is strongly recommended for any platform targeted for a carrier-class environment.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-PROVISIONING-MIB",
    **{"ciscoEntityProvMIB": ciscoEntityProvMIB,
       "ciscoEntityProvMIBObjects": ciscoEntityProvMIBObjects,
       "ceProvContainerTable": ceProvContainerTable,
       "ceProvContainerEntry": ceProvContainerEntry,
       "ceProvContainerStatus": ceProvContainerStatus,
       "ceProvContainerEquipped": ceProvContainerEquipped,
       "ceProvContainerDetected": ceProvContainerDetected,
       "ceProvMIBNotificationsPrefix": ceProvMIBNotificationsPrefix,
       "ceProvMIBNotifications": ceProvMIBNotifications,
       "ceProvMIBConformance": ceProvMIBConformance,
       "ceProvMIBCompliances": ceProvMIBCompliances,
       "ceProvMIBCompliance": ceProvMIBCompliance,
       "ceProvMIBGroups": ceProvMIBGroups,
       "ceProvContainerGroup": ceProvContainerGroup}
)
