# SNMP MIB module (CISCO-SSM-PROV-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SSM-PROV-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:38 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSsmProvMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 448)
)
if mibBuilder.loadTexts:
    ciscoSsmProvMIB.setRevisions(
        ("2005-02-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSsmProvMIB.setLastUpdated("200502150000Z")
if mibBuilder.loadTexts:
    ciscoSsmProvMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoSsmProvMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoSsmProvMIB.setDescription("This MIB is used to provision features on a Data Path Processor (DPP) of a Storage Service Module (SSM). A DPP is assigned to a contiguous set of ports. Each DPP can run one or more features independent of other DPPs on the module. Since the concept of a DPP is transparent to the network manager, ranges of ports are used to configure different features. A start and an end port are specified to identify a DPP and provision a feature.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSsmProvMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSsmProvMIBObjects = _CiscoSsmProvMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1)
)
_SsmProvConfiguration_ObjectIdentity = ObjectIdentity
ssmProvConfiguration = _SsmProvConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1)
)
_SsmProvFeatureTable_Object = MibTable
ssmProvFeatureTable = _SsmProvFeatureTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ssmProvFeatureTable.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureTable.setDescription("A table containing list of features that can be provisioned on an SSM.")
_SsmProvFeatureEntry_Object = MibTableRow
ssmProvFeatureEntry = _SsmProvFeatureEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 1, 1)
)
ssmProvFeatureEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SSM-PROV-MIB", "ssmProvFeatureName"),
)
if mibBuilder.loadTexts:
    ssmProvFeatureEntry.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureEntry.setDescription("An entry in the ssmProvFeatureTable that contains information on the features that can be configured on an SSM.")


class _SsmProvFeatureName_Type(SnmpAdminString):
    """Custom type ssmProvFeatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_SsmProvFeatureName_Type.__name__ = "SnmpAdminString"
_SsmProvFeatureName_Object = MibTableColumn
ssmProvFeatureName = _SsmProvFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 1, 1, 1),
    _SsmProvFeatureName_Type()
)
ssmProvFeatureName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ssmProvFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureName.setDescription("The name of the feature that can be provisioned on the SSM.")
_SsmProvFeatureNeedsImage_Type = TruthValue
_SsmProvFeatureNeedsImage_Object = MibTableColumn
ssmProvFeatureNeedsImage = _SsmProvFeatureNeedsImage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 1, 1, 2),
    _SsmProvFeatureNeedsImage_Type()
)
ssmProvFeatureNeedsImage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ssmProvFeatureNeedsImage.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureNeedsImage.setDescription("The object indicates if the feature needs an image name to be specified during provisioning. If the value of this object is 'true', then an image needs to be specified. If the value of this object is 'false', then an image does not need to be specified.")
_SsmProvFeatureIfTable_Object = MibTable
ssmProvFeatureIfTable = _SsmProvFeatureIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ssmProvFeatureIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfTable.setDescription("A table containing feature related information for interfaces. This table gives a list of interfaces that are assigned to different features. The interfaces supported are of the type fibreChannel. If a feature is removed from ssmProvFeatureTable, then corresponding entries in ssmProvFeatureIfTable will also get removed.")
_SsmProvFeatureIfEntry_Object = MibTableRow
ssmProvFeatureIfEntry = _SsmProvFeatureIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1)
)
ssmProvFeatureIfEntry.setIndexNames(
    (0, "CISCO-SSM-PROV-MIB", "ssmProvFeatureIfStartPort"),
    (0, "CISCO-SSM-PROV-MIB", "ssmProvFeatureIfEndPort"),
    (0, "CISCO-SSM-PROV-MIB", "ssmProvFeatureIfFeatureName"),
)
if mibBuilder.loadTexts:
    ssmProvFeatureIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfEntry.setDescription("This contains information on the SSM-feature membership of a interface.")
_SsmProvFeatureIfStartPort_Type = InterfaceIndex
_SsmProvFeatureIfStartPort_Object = MibTableColumn
ssmProvFeatureIfStartPort = _SsmProvFeatureIfStartPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1, 1),
    _SsmProvFeatureIfStartPort_Type()
)
ssmProvFeatureIfStartPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ssmProvFeatureIfStartPort.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfStartPort.setDescription("The starting interface index on the SSM card to which a feature is going to be assigned. A feature is assigned to a DPP by specifying a starting and ending port.")
_SsmProvFeatureIfEndPort_Type = InterfaceIndex
_SsmProvFeatureIfEndPort_Object = MibTableColumn
ssmProvFeatureIfEndPort = _SsmProvFeatureIfEndPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1, 2),
    _SsmProvFeatureIfEndPort_Type()
)
ssmProvFeatureIfEndPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ssmProvFeatureIfEndPort.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfEndPort.setDescription("The end interface index on the SSM card to which a feature is going to be assigned. A feature is assigned to a DPP by specifying a start and end port.")


class _SsmProvFeatureIfFeatureName_Type(SnmpAdminString):
    """Custom type ssmProvFeatureIfFeatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_SsmProvFeatureIfFeatureName_Type.__name__ = "SnmpAdminString"
_SsmProvFeatureIfFeatureName_Object = MibTableColumn
ssmProvFeatureIfFeatureName = _SsmProvFeatureIfFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1, 3),
    _SsmProvFeatureIfFeatureName_Type()
)
ssmProvFeatureIfFeatureName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ssmProvFeatureIfFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfFeatureName.setDescription("The SSM feature name bound to the interface. This must be one of the features listed in ssmProvFeatureTable.")


class _SsmProvFeatureIfForceRemove_Type(Integer32):
    """Custom type ssmProvFeatureIfForceRemove based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("forceReset", 1),
          ("noop", 2))
    )


_SsmProvFeatureIfForceRemove_Type.__name__ = "Integer32"
_SsmProvFeatureIfForceRemove_Object = MibTableColumn
ssmProvFeatureIfForceRemove = _SsmProvFeatureIfForceRemove_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1, 4),
    _SsmProvFeatureIfForceRemove_Type()
)
ssmProvFeatureIfForceRemove.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ssmProvFeatureIfForceRemove.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfForceRemove.setDescription("This object indicates if the provisioning should be forcefully removed. The object must be set concurrently with setting the corresponding instance of ssmProvFeatureIfRowStatus to 'destroy'. The 'forceReset' option will cause the configuration to be removed and the SSM card to be reset in the process. No action is taken if this object is set to 'noop'. The value of this object when read is always 'noop'.")


class _SsmProvFeatureIfPartnerImageURI_Type(SnmpAdminString):
    """Custom type ssmProvFeatureIfPartnerImageURI based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_SsmProvFeatureIfPartnerImageURI_Type.__name__ = "SnmpAdminString"
_SsmProvFeatureIfPartnerImageURI_Object = MibTableColumn
ssmProvFeatureIfPartnerImageURI = _SsmProvFeatureIfPartnerImageURI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1, 5),
    _SsmProvFeatureIfPartnerImageURI_Type()
)
ssmProvFeatureIfPartnerImageURI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ssmProvFeatureIfPartnerImageURI.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfPartnerImageURI.setDescription("The object representing the location on the local system, from where the partner image will be picked for installation. The value of this object is only relevant if the ssmProvFeatureNeedsImage object is set to 'true' for that feature in ssmProvFeatureTable.")
_SsmProvFeatureIfRowStatus_Type = RowStatus
_SsmProvFeatureIfRowStatus_Object = MibTableColumn
ssmProvFeatureIfRowStatus = _SsmProvFeatureIfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 2, 1, 6),
    _SsmProvFeatureIfRowStatus_Type()
)
ssmProvFeatureIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ssmProvFeatureIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfRowStatus.setDescription("The status of this conceptual row.")
_SsmProvDppTable_Object = MibTable
ssmProvDppTable = _SsmProvDppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ssmProvDppTable.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvDppTable.setDescription("A table containing DPP information for interfaces. This table gives a list of DPPs for every interface. Entries get added to the table when an SSM comes online and removed when it goes offline.")
_SsmProvDppEntry_Object = MibTableRow
ssmProvDppEntry = _SsmProvDppEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 3, 1)
)
ssmProvDppEntry.setIndexNames(
    (0, "CISCO-SSM-PROV-MIB", "ssmProvDppStartPort"),
)
if mibBuilder.loadTexts:
    ssmProvDppEntry.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvDppEntry.setDescription("This contains information on the DPP to interface association.")
_SsmProvDppStartPort_Type = InterfaceIndex
_SsmProvDppStartPort_Object = MibTableColumn
ssmProvDppStartPort = _SsmProvDppStartPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 3, 1, 1),
    _SsmProvDppStartPort_Type()
)
ssmProvDppStartPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ssmProvDppStartPort.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvDppStartPort.setDescription("The starting interface index on the SSM card that corresponds to a DPP.")
_SsmProvDppEndPort_Type = InterfaceIndex
_SsmProvDppEndPort_Object = MibTableColumn
ssmProvDppEndPort = _SsmProvDppEndPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 3, 1, 2),
    _SsmProvDppEndPort_Type()
)
ssmProvDppEndPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ssmProvDppEndPort.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvDppEndPort.setDescription("The ending interface index on the SSM card that corresponds to a DPP.")


class _SsmProvDppName_Type(SnmpAdminString):
    """Custom type ssmProvDppName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_SsmProvDppName_Type.__name__ = "SnmpAdminString"
_SsmProvDppName_Object = MibTableColumn
ssmProvDppName = _SsmProvDppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 1, 1, 3, 1, 3),
    _SsmProvDppName_Type()
)
ssmProvDppName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ssmProvDppName.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvDppName.setDescription("The DPP that is associated with the given starting and ending interface.")
_CiscoSsmProvMIBConform_ObjectIdentity = ObjectIdentity
ciscoSsmProvMIBConform = _CiscoSsmProvMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2)
)
_SsmProvMIBCompliances_ObjectIdentity = ObjectIdentity
ssmProvMIBCompliances = _SsmProvMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2, 1)
)
_SsmProvMIBGroups_ObjectIdentity = ObjectIdentity
ssmProvMIBGroups = _SsmProvMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2, 2)
)

# Managed Objects groups

ssmProvFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2, 2, 1)
)
ssmProvFeatureGroup.setObjects(
    ("CISCO-SSM-PROV-MIB", "ssmProvFeatureNeedsImage")
)
if mibBuilder.loadTexts:
    ssmProvFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureGroup.setDescription("A collection of objects related to SSM features.")

ssmProvFeatureIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2, 2, 2)
)
ssmProvFeatureIfGroup.setObjects(
      *(("CISCO-SSM-PROV-MIB", "ssmProvFeatureIfForceRemove"),
        ("CISCO-SSM-PROV-MIB", "ssmProvFeatureIfPartnerImageURI"),
        ("CISCO-SSM-PROV-MIB", "ssmProvFeatureIfRowStatus"))
)
if mibBuilder.loadTexts:
    ssmProvFeatureIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvFeatureIfGroup.setDescription("A collection of objects related to SSM Feature to Interface mapping . ")

ssmProvDppGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2, 2, 3)
)
ssmProvDppGroup.setObjects(
      *(("CISCO-SSM-PROV-MIB", "ssmProvDppEndPort"),
        ("CISCO-SSM-PROV-MIB", "ssmProvDppName"))
)
if mibBuilder.loadTexts:
    ssmProvDppGroup.setStatus("current")
if mibBuilder.loadTexts:
    ssmProvDppGroup.setDescription("A collection of objects related to DPP to interface mapping.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ssmProvMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 448, 2, 1, 1)
)
ssmProvMIBCompliance.setObjects(
      *(("CISCO-SSM-PROV-MIB", "ssmProvFeatureGroup"),
        ("CISCO-SSM-PROV-MIB", "ssmProvFeatureIfGroup"),
        ("CISCO-SSM-PROV-MIB", "ssmProvDppGroup"))
)
if mibBuilder.loadTexts:
    ssmProvMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ssmProvMIBCompliance.setDescription("The compliance statement for entities which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SSM-PROV-MIB",
    **{"ciscoSsmProvMIB": ciscoSsmProvMIB,
       "ciscoSsmProvMIBObjects": ciscoSsmProvMIBObjects,
       "ssmProvConfiguration": ssmProvConfiguration,
       "ssmProvFeatureTable": ssmProvFeatureTable,
       "ssmProvFeatureEntry": ssmProvFeatureEntry,
       "ssmProvFeatureName": ssmProvFeatureName,
       "ssmProvFeatureNeedsImage": ssmProvFeatureNeedsImage,
       "ssmProvFeatureIfTable": ssmProvFeatureIfTable,
       "ssmProvFeatureIfEntry": ssmProvFeatureIfEntry,
       "ssmProvFeatureIfStartPort": ssmProvFeatureIfStartPort,
       "ssmProvFeatureIfEndPort": ssmProvFeatureIfEndPort,
       "ssmProvFeatureIfFeatureName": ssmProvFeatureIfFeatureName,
       "ssmProvFeatureIfForceRemove": ssmProvFeatureIfForceRemove,
       "ssmProvFeatureIfPartnerImageURI": ssmProvFeatureIfPartnerImageURI,
       "ssmProvFeatureIfRowStatus": ssmProvFeatureIfRowStatus,
       "ssmProvDppTable": ssmProvDppTable,
       "ssmProvDppEntry": ssmProvDppEntry,
       "ssmProvDppStartPort": ssmProvDppStartPort,
       "ssmProvDppEndPort": ssmProvDppEndPort,
       "ssmProvDppName": ssmProvDppName,
       "ciscoSsmProvMIBConform": ciscoSsmProvMIBConform,
       "ssmProvMIBCompliances": ssmProvMIBCompliances,
       "ssmProvMIBCompliance": ssmProvMIBCompliance,
       "ssmProvMIBGroups": ssmProvMIBGroups,
       "ssmProvFeatureGroup": ssmProvFeatureGroup,
       "ssmProvFeatureIfGroup": ssmProvFeatureIfGroup,
       "ssmProvDppGroup": ssmProvDppGroup}
)
