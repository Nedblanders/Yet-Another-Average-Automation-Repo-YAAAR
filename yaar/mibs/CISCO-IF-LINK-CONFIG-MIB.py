# SNMP MIB module (CISCO-IF-LINK-CONFIG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IF-LINK-CONFIG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:54 2026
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

(CiscoLocationSpecifier,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoLocationSpecifier")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIfLinkConfigMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 175)
)
if mibBuilder.loadTexts:
    ciscoIfLinkConfigMIB.setRevisions(
        ("2001-10-05 00:00",
         "2000-09-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIfLinkConfigMIB.setLastUpdated("200110050000Z")
if mibBuilder.loadTexts:
    ciscoIfLinkConfigMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIfLinkConfigMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoIfLinkConfigMIB.setDescription("The MIB module for configuration of bulk distribution (de-multiplexing of traffic from higher-bandwidth to lower-bandwidth interfaces). Terminology : bulk-distribution : The bulk distribution is the feature by which a line/interface on one module can replace the line for the other. bulk-distribution module : The module which links its interfaces to the target module. target module : A module that gets incoming traffic from a bulk distribution module rather than from a back card. The Module which supports bulk distribution, converts traffic from its lines (may be T3, OC-N) to lines on the target module (may be T3, T1 etc). The bulk distribution is achieved by having a point-to-point connection (bulk-distribution bus) between the bulk-distribution module and the target module. The benefit of bulk distribution is that the target module need not have the back cards. The lines/interfaces from bulk-distribution module will be used as lines for the target module. An example is given here on linking interfaces. |------------------------------------------------| | | | |------------------------------| | | | | | | | | | |-------------| | | Ta|rget Module | | | | | ------- ------- ------- --------------- | | | | | | | | | | | | | | | | | T1 | | T1 | |T1 | | Bulk | |card | |card | |card | | Distribution | | | | | | | | | | | | | | | | Module | | | | | | | | | | | | | | | | (T3 card) | | | | | | | | | ------- ------- ------- --------------- ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CilConfigMIBObjects_ObjectIdentity = ObjectIdentity
cilConfigMIBObjects = _CilConfigMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1)
)
_CilConfig_ObjectIdentity = ObjectIdentity
cilConfig = _CilConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1)
)
_CilConfTable_Object = MibTable
cilConfTable = _CilConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cilConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cilConfTable.setDescription("The interface link configuration table.")
_CilConfEntry_Object = MibTableRow
cilConfEntry = _CilConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1, 1, 1)
)
cilConfEntry.setIndexNames(
    (0, "CISCO-IF-LINK-CONFIG-MIB", "cilSourceInterface"),
)
if mibBuilder.loadTexts:
    cilConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cilConfEntry.setDescription("An entry in the cilConfTable. This entry is used for linking an interface identified by cilSourceInterface to an interface identified by cilTaregetModuleInterface. The entries are created and deleted using the cilRowStatus object. An interface on the bulk-distribution module cannot be linked to multiple interfaces in the target module.")
_CilSourceInterface_Type = InterfaceIndex
_CilSourceInterface_Object = MibTableColumn
cilSourceInterface = _CilSourceInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1, 1, 1, 1),
    _CilSourceInterface_Type()
)
cilSourceInterface.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cilSourceInterface.setStatus("current")
if mibBuilder.loadTexts:
    cilSourceInterface.setDescription("An interface of the bulk-distribution module (Source) which will be linked with the interface of the target module. It represents an entry in the ifTable.")
_CilTargetModuleInterface_Type = CiscoLocationSpecifier
_CilTargetModuleInterface_Object = MibTableColumn
cilTargetModuleInterface = _CilTargetModuleInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1, 1, 1, 2),
    _CilTargetModuleInterface_Type()
)
cilTargetModuleInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cilTargetModuleInterface.setStatus("current")
if mibBuilder.loadTexts:
    cilTargetModuleInterface.setDescription("Location of the managed entity on the target module. Following is the supported format for this object and all the values must be present. shelf=<value>, slot=<value>, subSlot=<value> port =<value>. The zero length value for this object is not supported.")
_CilRowStatus_Type = RowStatus
_CilRowStatus_Object = MibTableColumn
cilRowStatus = _CilRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1, 1, 1, 3),
    _CilRowStatus_Type()
)
cilRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cilRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cilRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in the table. The cilTargetModuleFramingType need not be specified to create a row. If cilTargetModuleFramingType is not specified, a default value will be assumed as described in the description of cilTargetModuleFramingType.")


class _CilTargetModuleFramingType_Type(Integer32):
    """Custom type cilTargetModuleFramingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("dsx1D4", 2),
          ("dsx1ESF", 3))
    )


_CilTargetModuleFramingType_Type.__name__ = "Integer32"
_CilTargetModuleFramingType_Object = MibTableColumn
cilTargetModuleFramingType = _CilTargetModuleFramingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 1, 1, 1, 1, 4),
    _CilTargetModuleFramingType_Type()
)
cilTargetModuleFramingType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cilTargetModuleFramingType.setStatus("current")
if mibBuilder.loadTexts:
    cilTargetModuleFramingType.setDescription("This object identifies the framing type of the target interface. notApplicable(1) can not be set. dsx1ESF Extended SuperFrame DS1 (T1.107) dsx1D4 AT&T D4 format DS1 (T1.107) Default value is dsx1ESF(3) if cilTargetModuleInterface is a T1 interface and sonet/sdh byte-synchronous mapping is used on the cilSourceInterface. Otherwise, the default value is notApplicable(1). ")
_CilConfigMIBConformance_ObjectIdentity = ObjectIdentity
cilConfigMIBConformance = _CilConfigMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3)
)
_CilConfigMIBCompliances_ObjectIdentity = ObjectIdentity
cilConfigMIBCompliances = _CilConfigMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3, 1)
)
_CilConfigMIBGroups_ObjectIdentity = ObjectIdentity
cilConfigMIBGroups = _CilConfigMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3, 2)
)

# Managed Objects groups

cilConfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3, 2, 1)
)
cilConfMIBGroup.setObjects(
      *(("CISCO-IF-LINK-CONFIG-MIB", "cilTargetModuleInterface"),
        ("CISCO-IF-LINK-CONFIG-MIB", "cilRowStatus"))
)
if mibBuilder.loadTexts:
    cilConfMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cilConfMIBGroup.setDescription("These are objects related to interface link configuration group. This group has been replaced by cilConfMIBGroupRev1.")

cilConfMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3, 2, 2)
)
cilConfMIBGroupRev1.setObjects(
      *(("CISCO-IF-LINK-CONFIG-MIB", "cilTargetModuleInterface"),
        ("CISCO-IF-LINK-CONFIG-MIB", "cilRowStatus"),
        ("CISCO-IF-LINK-CONFIG-MIB", "cilTargetModuleFramingType"))
)
if mibBuilder.loadTexts:
    cilConfMIBGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cilConfMIBGroupRev1.setDescription("These are objects related to interface link configuration group. This group replaces the cilConfMIBGroup.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cilConfigMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3, 1, 1)
)
cilConfigMIBCompliance.setObjects(
    ("CISCO-IF-LINK-CONFIG-MIB", "cilConfMIBGroup")
)
if mibBuilder.loadTexts:
    cilConfigMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cilConfigMIBCompliance.setDescription("The Compliance statement for interface link configuration group. This has been replaced by the cilConfigMIBComplianceRev1 statement.")

cilConfigMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 175, 3, 1, 2)
)
cilConfigMIBComplianceRev1.setObjects(
    ("CISCO-IF-LINK-CONFIG-MIB", "cilConfMIBGroupRev1")
)
if mibBuilder.loadTexts:
    cilConfigMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cilConfigMIBComplianceRev1.setDescription("The Compliance statement for interface link configuration group. This statement replaces cilConfigMIBCompliance statement.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IF-LINK-CONFIG-MIB",
    **{"ciscoIfLinkConfigMIB": ciscoIfLinkConfigMIB,
       "cilConfigMIBObjects": cilConfigMIBObjects,
       "cilConfig": cilConfig,
       "cilConfTable": cilConfTable,
       "cilConfEntry": cilConfEntry,
       "cilSourceInterface": cilSourceInterface,
       "cilTargetModuleInterface": cilTargetModuleInterface,
       "cilRowStatus": cilRowStatus,
       "cilTargetModuleFramingType": cilTargetModuleFramingType,
       "cilConfigMIBConformance": cilConfigMIBConformance,
       "cilConfigMIBCompliances": cilConfigMIBCompliances,
       "cilConfigMIBCompliance": cilConfigMIBCompliance,
       "cilConfigMIBComplianceRev1": cilConfigMIBComplianceRev1,
       "cilConfigMIBGroups": cilConfigMIBGroups,
       "cilConfMIBGroup": cilConfMIBGroup,
       "cilConfMIBGroupRev1": cilConfMIBGroupRev1}
)
