# SNMP MIB module (DOCS-IF-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-IF-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:26:06 2026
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

(docsIfCmtsCmStatusEntry,
 docsIfMib) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfCmtsCmStatusEntry",
    "docsIfMib")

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

docsIfExtMib = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 21)
)
if mibBuilder.loadTexts:
    docsIfExtMib.setRevisions(
        ("1900-10-08 00:00",)
    )
if mibBuilder.loadTexts:
    docsIfExtMib.setLastUpdated("0011160000Z")
if mibBuilder.loadTexts:
    docsIfExtMib.setOrganization("IETF IPCDN Working Group")
if mibBuilder.loadTexts:
    docsIfExtMib.setContactInfo(" ")
if mibBuilder.loadTexts:
    docsIfExtMib.setDescription("This is the extension Module to rfc2670 DOCS-IF-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class DocsisVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("docsis10", 1),
          ("docsis11", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the docsis version number."


# MIB Managed Objects in the order of their OIDs

_DocsIfDocsisCapability_Type = DocsisVersion
_DocsIfDocsisCapability_Object = MibScalar
docsIfDocsisCapability = _DocsIfDocsisCapability_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 1),
    _DocsIfDocsisCapability_Type()
)
docsIfDocsisCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfDocsisCapability.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDocsisCapability.setDescription("Indication of the DOCSIS capability of the device.")
_DocsIfDocsisOperMode_Type = DocsisVersion
_DocsIfDocsisOperMode_Object = MibScalar
docsIfDocsisOperMode = _DocsIfDocsisOperMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 2),
    _DocsIfDocsisOperMode_Type()
)
docsIfDocsisOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfDocsisOperMode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDocsisOperMode.setDescription("Indication whether the device has registered as a 1.0 or 1.1. For CMTS and unregistered CM, it is always the same as docsDocsisCapability.")
_DocsIfCmtsCmStatusExtTable_Object = MibTable
docsIfCmtsCmStatusExtTable = _DocsIfCmtsCmStatusExtTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 3)
)
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtTable.setDescription("A set of objects in the CMTS, maintained for each Cable Modem connected to this CMTS.")
_DocsIfCmtsCmStatusExtEntry_Object = MibTableRow
docsIfCmtsCmStatusExtEntry = _DocsIfCmtsCmStatusExtEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 3, 1)
)
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtEntry.setDescription("Status information for a single Cable Modem. An entry in this table exists for each Cable Modem which is connected to the CMTS.")
_DocsIfCmtsCmStatusDocsisMode_Type = DocsisVersion
_DocsIfCmtsCmStatusDocsisMode_Object = MibTableColumn
docsIfCmtsCmStatusDocsisMode = _DocsIfCmtsCmStatusDocsisMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 3, 1, 1),
    _DocsIfCmtsCmStatusDocsisMode_Type()
)
docsIfCmtsCmStatusDocsisMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDocsisMode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDocsisMode.setDescription("Indication whether the CM has registered as a 1.0 or 1.1 modem")
_DocsIfExtConformance_ObjectIdentity = ObjectIdentity
docsIfExtConformance = _DocsIfExtConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4)
)
_DocsIfExtCompliances_ObjectIdentity = ObjectIdentity
docsIfExtCompliances = _DocsIfExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4, 1)
)
_DocsIfExtGroups_ObjectIdentity = ObjectIdentity
docsIfExtGroups = _DocsIfExtGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4, 2)
)
docsIfCmtsCmStatusEntry.registerAugmentions(
    ("DOCS-IF-EXT-MIB",
     "docsIfCmtsCmStatusExtEntry")
)
docsIfCmtsCmStatusExtEntry.setIndexNames(*docsIfCmtsCmStatusEntry.getIndexNames())

# Managed Objects groups

docsIfDocsisVersionGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4, 2, 1)
)
docsIfDocsisVersionGroup.setObjects(
      *(("DOCS-IF-EXT-MIB", "docsIfDocsisCapability"),
        ("DOCS-IF-EXT-MIB", "docsIfDocsisOperMode"))
)
if mibBuilder.loadTexts:
    docsIfDocsisVersionGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDocsisVersionGroup.setDescription("Object group to indicates DOCSIS version.")

docsIfExtGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4, 2, 2)
)
docsIfExtGroup.setObjects(
    ("DOCS-IF-EXT-MIB", "docsIfCmtsCmStatusDocsisMode")
)
if mibBuilder.loadTexts:
    docsIfExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExtGroup.setDescription("Mandatory implementation group for CMTS.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsIfExtCmCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4, 1, 1)
)
docsIfExtCmCompliance.setObjects(
    ("DOCS-IF-EXT-MIB", "docsIfDocsisVersionGroup")
)
if mibBuilder.loadTexts:
    docsIfExtCmCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIfExtCmCompliance.setDescription("The compliance statement.")

docsIfExtCmtsCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 127, 21, 4, 1, 2)
)
docsIfExtCmtsCompliance.setObjects(
      *(("DOCS-IF-EXT-MIB", "docsIfExtGroup"),
        ("DOCS-IF-EXT-MIB", "docsIfDocsisVersionGroup"))
)
if mibBuilder.loadTexts:
    docsIfExtCmtsCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIfExtCmtsCompliance.setDescription("The compliance statement.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-IF-EXT-MIB",
    **{"DocsisVersion": DocsisVersion,
       "docsIfExtMib": docsIfExtMib,
       "docsIfDocsisCapability": docsIfDocsisCapability,
       "docsIfDocsisOperMode": docsIfDocsisOperMode,
       "docsIfCmtsCmStatusExtTable": docsIfCmtsCmStatusExtTable,
       "docsIfCmtsCmStatusExtEntry": docsIfCmtsCmStatusExtEntry,
       "docsIfCmtsCmStatusDocsisMode": docsIfCmtsCmStatusDocsisMode,
       "docsIfExtConformance": docsIfExtConformance,
       "docsIfExtCompliances": docsIfExtCompliances,
       "docsIfExtCmCompliance": docsIfExtCmCompliance,
       "docsIfExtCmtsCompliance": docsIfExtCmtsCompliance,
       "docsIfExtGroups": docsIfExtGroups,
       "docsIfDocsisVersionGroup": docsIfDocsisVersionGroup,
       "docsIfExtGroup": docsIfExtGroup}
)
