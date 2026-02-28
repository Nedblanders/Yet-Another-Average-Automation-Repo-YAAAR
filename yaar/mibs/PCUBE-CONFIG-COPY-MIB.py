# SNMP MIB module (PCUBE-CONFIG-COPY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PCUBE-CONFIG-COPY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:48 2026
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

(pcubeMgmt,) = mibBuilder.importSymbols(
    "PCUBE-SMI",
    "pcubeMgmt")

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

pcubeConfigCopyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1)
)
if mibBuilder.loadTexts:
    pcubeConfigCopyMIB.setRevisions(
        ("2006-04-06 20:00",
         "2002-01-14 20:00")
    )
if mibBuilder.loadTexts:
    pcubeConfigCopyMIB.setLastUpdated("200604062000Z")
if mibBuilder.loadTexts:
    pcubeConfigCopyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    pcubeConfigCopyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sce@cisco.com")
if mibBuilder.loadTexts:
    pcubeConfigCopyMIB.setDescription("This MIB facilitates writing of running configuration of the SCOS to startup configuration. A config-copy operation is a request to copy a configuration file of a running SCOS. The term 'agent-config' will be used in this MIB to refer to either the running config or the startup config. The term SCE refers to Service Control Engine")


# Types definitions


# TEXTUAL-CONVENTIONS



class ConfigFileType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("startupConfig", 1),
          ("runningConfig", 2))
    )

    if mibBuilder.loadTexts:
        description = "The various types of files on which a config-copy operation can be performed."


# MIB Managed Objects in the order of their OIDs

_PcubeConfigCopyMIBObjects_ObjectIdentity = ObjectIdentity
pcubeConfigCopyMIBObjects = _PcubeConfigCopyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1)
)
_PcubeCopy_ObjectIdentity = ObjectIdentity
pcubeCopy = _PcubeCopy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1)
)
_PcubeCopyTable_Object = MibTable
pcubeCopyTable = _PcubeCopyTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    pcubeCopyTable.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopyTable.setDescription("A table of config-copy requests.")
_PcubeCopyEntry_Object = MibTableRow
pcubeCopyEntry = _PcubeCopyEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1, 1, 1)
)
pcubeCopyEntry.setIndexNames(
    (0, "PCUBE-CONFIG-COPY-MIB", "pcubeCopyIndex"),
)
if mibBuilder.loadTexts:
    pcubeCopyEntry.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopyEntry.setDescription("A config-copy request. A management station wishing to save the running config may use any number to be used as an index. The station should then create the associated instance of the row status and row index objects. It should be noted however that currently 'pcubeCopySourceFileType' must be of 'runningConfig' type and 'pcubeCopyDestFileType' must be of 'startupConfig' type (that are the default values). After setting pcubeCopySourceFileType and pcubeCopyDestFileType objects by explicit SNMP request or or by default, the row status should be set to createAndGo to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of 'createAndGo(4)'.")


class _PcubeCopyIndex_Type(Integer32):
    """Custom type pcubeCopyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PcubeCopyIndex_Type.__name__ = "Integer32"
_PcubeCopyIndex_Object = MibTableColumn
pcubeCopyIndex = _PcubeCopyIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1, 1, 1, 1),
    _PcubeCopyIndex_Type()
)
pcubeCopyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pcubeCopyIndex.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopyIndex.setDescription("Object which specifies a unique entry in the pcubeCopyTable. A management station wishing to initiate a config-copy operation should use a random value for this object when creating or modifying an instance of a 'pcubeCopyEntry'. The RowStatus semantics of the 'pcubeCopyEntryRowStatus' object will prevent access conflicts.")
_PcubeCopyEntryRowStatus_Type = RowStatus
_PcubeCopyEntryRowStatus_Object = MibTableColumn
pcubeCopyEntryRowStatus = _PcubeCopyEntryRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1, 1, 1, 2),
    _PcubeCopyEntryRowStatus_Type()
)
pcubeCopyEntryRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pcubeCopyEntryRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopyEntryRowStatus.setDescription("This object can be used for creating/deleting entries from the table.")
_PcubeCopySourceFileType_Type = ConfigFileType
_PcubeCopySourceFileType_Object = MibTableColumn
pcubeCopySourceFileType = _PcubeCopySourceFileType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1, 1, 1, 3),
    _PcubeCopySourceFileType_Type()
)
pcubeCopySourceFileType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pcubeCopySourceFileType.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopySourceFileType.setDescription("Specifies the type of file to copy from. Currently only 'runningConfig(2)' is supported.")
_PcubeCopyDestFileType_Type = ConfigFileType
_PcubeCopyDestFileType_Object = MibTableColumn
pcubeCopyDestFileType = _PcubeCopyDestFileType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 1, 1, 1, 1, 4),
    _PcubeCopyDestFileType_Type()
)
pcubeCopyDestFileType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pcubeCopyDestFileType.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopyDestFileType.setDescription("Specifies the type of file to copy to. currently only 'startupConfig(1)' is supported.")
_PcubeConfigCopyMIBConformance_ObjectIdentity = ObjectIdentity
pcubeConfigCopyMIBConformance = _PcubeConfigCopyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 2)
)
_PcubeConfigCopyMIBGroups_ObjectIdentity = ObjectIdentity
pcubeConfigCopyMIBGroups = _PcubeConfigCopyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 2, 1)
)
_PcubeConfigCopyMIBCompliances_ObjectIdentity = ObjectIdentity
pcubeConfigCopyMIBCompliances = _PcubeConfigCopyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 2, 2)
)

# Managed Objects groups

pcubeCopyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 2, 1, 1)
)
pcubeCopyGroup.setObjects(
      *(("PCUBE-CONFIG-COPY-MIB", "pcubeCopyEntryRowStatus"),
        ("PCUBE-CONFIG-COPY-MIB", "pcubeCopySourceFileType"),
        ("PCUBE-CONFIG-COPY-MIB", "pcubeCopyDestFileType"))
)
if mibBuilder.loadTexts:
    pcubeCopyGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeCopyGroup.setDescription("A collection of objects used for specifying the configuration of the copy operation.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

pcubeConfigCopyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5655, 3, 1, 2, 2, 1)
)
pcubeConfigCopyMIBCompliance.setObjects(
    ("PCUBE-CONFIG-COPY-MIB", "pcubeCopyGroup")
)
if mibBuilder.loadTexts:
    pcubeConfigCopyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pcubeConfigCopyMIBCompliance.setDescription("A compliance statement defined in this MIB module, for SCE SNMP agents.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "PCUBE-CONFIG-COPY-MIB",
    **{"ConfigFileType": ConfigFileType,
       "pcubeConfigCopyMIB": pcubeConfigCopyMIB,
       "pcubeConfigCopyMIBObjects": pcubeConfigCopyMIBObjects,
       "pcubeCopy": pcubeCopy,
       "pcubeCopyTable": pcubeCopyTable,
       "pcubeCopyEntry": pcubeCopyEntry,
       "pcubeCopyIndex": pcubeCopyIndex,
       "pcubeCopyEntryRowStatus": pcubeCopyEntryRowStatus,
       "pcubeCopySourceFileType": pcubeCopySourceFileType,
       "pcubeCopyDestFileType": pcubeCopyDestFileType,
       "pcubeConfigCopyMIBConformance": pcubeConfigCopyMIBConformance,
       "pcubeConfigCopyMIBGroups": pcubeConfigCopyMIBGroups,
       "pcubeCopyGroup": pcubeCopyGroup,
       "pcubeConfigCopyMIBCompliances": pcubeConfigCopyMIBCompliances,
       "pcubeConfigCopyMIBCompliance": pcubeConfigCopyMIBCompliance}
)
