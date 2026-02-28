# SNMP MIB module (CISCO-ATM-TRAFFIC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-TRAFFIC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:36 2026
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

(atmTrafficDescrParamEntry,) = mibBuilder.importSymbols(
    "ATM-MIB",
    "atmTrafficDescrParamEntry")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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

ciscoAtmTrafficExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11)
)
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIB.setRevisions(
        ("2002-08-26 00:00",
         "2001-11-01 00:00",
         "1997-05-29 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIB.setLastUpdated("200208260000Z")
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIB.setDescription("This MIB module is an extension to traffic OIDs and variables defined in rfc1695.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAtmTrafficExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmTrafficExtMIBObjects = _CiscoAtmTrafficExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1)
)
_CiscoAtmTrafficTypeExt_ObjectIdentity = ObjectIdentity
ciscoAtmTrafficTypeExt = _CiscoAtmTrafficTypeExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 1)
)
_AtmNoClpNoScrCdvt_ObjectIdentity = ObjectIdentity
atmNoClpNoScrCdvt = _AtmNoClpNoScrCdvt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 1, 1)
)
if mibBuilder.loadTexts:
    atmNoClpNoScrCdvt.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmNoClpNoScrCdvt.setDescription("Specifies peak cell rate for CLP, and cell delay variation tolerance: Parameter 1: CLP=0+1 peak cell rate in cells per second Parameter 2: CDVT in cell-times Parameter 3: not used Parameter 4: not used Parameter 5: not used. This traffic descriptor is for cbr, abr or ubr service categories, desiring to specify the cdvt as well as pcr.")
_AtmClpScrMbsCdvt_ObjectIdentity = ObjectIdentity
atmClpScrMbsCdvt = _AtmClpScrMbsCdvt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 1, 2)
)
if mibBuilder.loadTexts:
    atmClpScrMbsCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmClpScrMbsCdvt.setDescription("This traffic descriptor is for Peak Cell Rate (PCR), Sustained Cell Rate (SCR), Maximum Burst Size applied to SCR, and Cell Delay Variation Tolerance applied to PCR. The use of the parameter vector for this type: Parameter 1: CLP=0+1 peak cell rate in cells per second Parameter 2: CLP=0 sustained cell rate in cells per second. Parameter 3: maximum burst size in cells Parameter 4: CDVT in cell-times Parameter 5: not used.")
_AtmNoClpScrMbsCdvt_ObjectIdentity = ObjectIdentity
atmNoClpScrMbsCdvt = _AtmNoClpScrMbsCdvt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 1, 3)
)
if mibBuilder.loadTexts:
    atmNoClpScrMbsCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpScrMbsCdvt.setDescription("This traffic descriptor is for Peak Cell Rate (PCR), Sustained Cell Rate (SCR), Maximum Burst Size applied to SCR, and Cell Delay Variation Tolerance applied to PCR. The use of the parameter vector for this type: Parameter 1: CLP=0+1 peak cell rate in cells per second Parameter 2: CLP=0+1 sustained cell rate in cells per second. Parameter 3: maximum burst size in cells Parameter 4: CDVT in cell-times Parameter 5: not used.")
_AtmNoClpMcr_ObjectIdentity = ObjectIdentity
atmNoClpMcr = _AtmNoClpMcr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 1, 4)
)
if mibBuilder.loadTexts:
    atmNoClpMcr.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpMcr.setDescription("This traffic descriptor is for Peak Cell Rate (PCR) and Minimum Cell Rate (MCR). The use of the parameter vector for this type: Parameter 1: CLP=0+1 peak cell rate in cells per second Parameter 2: CLP=0+1 minimum cell rate in cells per second. Parameter 3: not used. Parameter 4: not used. Parameter 5: not used.")
_AtmNoClpMcrCdvt_ObjectIdentity = ObjectIdentity
atmNoClpMcrCdvt = _AtmNoClpMcrCdvt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 1, 5)
)
if mibBuilder.loadTexts:
    atmNoClpMcrCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpMcrCdvt.setDescription("This traffic descriptor is for Peak Cell Rate (PCR), Minimum Cell Rate (MCR), and Cell Delay Variation Tolerance applied to PCR. The use of the parameter vector for this type: Parameter 1: CLP=0+1 peak cell rate in cells per second Parameter 2: CDVT in cell-times Parameter 3: CLP=0+1 minimum cell rate in cells per second. Parameter 4: not used. Parameter 5: not used.")
_CiscoAtmTrafficTableExt_ObjectIdentity = ObjectIdentity
ciscoAtmTrafficTableExt = _CiscoAtmTrafficTableExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 2)
)
_AtmTrafficDescrParamExtTable_Object = MibTable
atmTrafficDescrParamExtTable = _AtmTrafficDescrParamExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 2, 1)
)
if mibBuilder.loadTexts:
    atmTrafficDescrParamExtTable.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParamExtTable.setDescription("Provide additional information specifying traffic parameters for a VC/VP.")
_AtmTrafficDescrParamExtEntry_Object = MibTableRow
atmTrafficDescrParamExtEntry = _AtmTrafficDescrParamExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    atmTrafficDescrParamExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParamExtEntry.setDescription(" An entry in the Traffic Parameter Descriptor extension table.")


class _AtmTrafficExplicitServCategory_Type(Integer32):
    """Custom type atmTrafficExplicitServCategory based on Integer32"""
    defaultValue = 6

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
        *(("cbr", 1),
          ("vbrRt", 2),
          ("vbrNrt", 3),
          ("abr", 4),
          ("ubr", 5),
          ("notDef", 6))
    )


_AtmTrafficExplicitServCategory_Type.__name__ = "Integer32"
_AtmTrafficExplicitServCategory_Object = MibTableColumn
atmTrafficExplicitServCategory = _AtmTrafficExplicitServCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 2, 1, 1, 1),
    _AtmTrafficExplicitServCategory_Type()
)
atmTrafficExplicitServCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficExplicitServCategory.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficExplicitServCategory.setDescription("This objects indicates the Service Category specified by the Traffic Descriptor. If it is defined, the setting of this object determines the Service Category used for the connection. This then limits the possible Traffic Descriptor Types as follows: Explicit Service Category Type may only be ----------------------------------------- cbr atmNoClpNoScr. atmClpNoTaggingNoScr atmClpTaggingNoScr atmNoClpNoScrCdvt abr/ubr atmNoTrafficDescriptor atmNoClpNoScr. atmNoClpNoScrCdvt atmNoClpMcr -- ubr+/abr atmNoClpMcrCdvt -- ubr+/abr vbr atmNoClpScr atmClpNoTaggingScr atmClpTaggingScr atmClpScrMbsCdvt atmNoClpScrMbsCdvt ----------------------------------------- If the settings of Service Category and Traffic Descriptor Type are not compatible, the row can not be made active.")


class _AtmTrafficDerivedServCategory_Type(Integer32):
    """Custom type atmTrafficDerivedServCategory based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("cbr", 1),
          ("vbrRt", 2),
          ("vbrNrt", 3),
          ("abr", 4),
          ("ubr", 5))
    )


_AtmTrafficDerivedServCategory_Type.__name__ = "Integer32"
_AtmTrafficDerivedServCategory_Object = MibTableColumn
atmTrafficDerivedServCategory = _AtmTrafficDerivedServCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 2, 1, 1, 2),
    _AtmTrafficDerivedServCategory_Type()
)
atmTrafficDerivedServCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmTrafficDerivedServCategory.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDerivedServCategory.setDescription("This object indicates the Service Category derived from the Traffic Descriptor. If the object atmTrafficExplicitServCategory has a defined value, then this object mirrors that value. If Explicit Service Category has the value notDef, then this object reflects the Service Category derived from the Traffic Descriptor Type as follows: Traffic Descriptor Service Type Category ----------------------------------------- atmNoTrafficDescriptor ubr atmNoClpMcr abr atmNoClpMcrCdvt abr atmNoClpNoScr --| atmClpNoTaggingNoScr |-- cbr atmClpTaggingNoScr | atmNoClpNoScrCdvt --| atmNoClpScr --| atmClpNoTaggingScr |-- vbr-rt atmClpScrMbsCdvt | atmNoClpScrMbsCdvt | atmClpTaggingScr --| -----------------------------------------")


class _AtmTrafficDescriptorName_Type(SnmpAdminString):
    """Custom type atmTrafficDescriptorName based on SnmpAdminString"""
    defaultValue = OctetString("")


_AtmTrafficDescriptorName_Type.__name__ = "SnmpAdminString"
_AtmTrafficDescriptorName_Object = MibTableColumn
atmTrafficDescriptorName = _AtmTrafficDescriptorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 1, 2, 1, 1, 3),
    _AtmTrafficDescriptorName_Type()
)
atmTrafficDescriptorName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescriptorName.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescriptorName.setDescription("A human readable string that contains the unique name of this Traffic Descriptor. This object will return a zero-length string if value is not set.")
_CiscoAtmTrafficExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmTrafficExtMIBConformance = _CiscoAtmTrafficExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3)
)
_CiscoAtmTrafficExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmTrafficExtMIBCompliances = _CiscoAtmTrafficExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3, 1)
)
_CiscoAtmTrafficExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmTrafficExtMIBGroups = _CiscoAtmTrafficExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3, 2)
)
atmTrafficDescrParamEntry.registerAugmentions(
    ("CISCO-ATM-TRAFFIC-MIB",
     "atmTrafficDescrParamExtEntry")
)
atmTrafficDescrParamExtEntry.setIndexNames(*atmTrafficDescrParamEntry.getIndexNames())

# Managed Objects groups

ciscoAtmTrafficTableExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3, 2, 1)
)
ciscoAtmTrafficTableExtMIBGroup.setObjects(
      *(("CISCO-ATM-TRAFFIC-MIB", "atmTrafficExplicitServCategory"),
        ("CISCO-ATM-TRAFFIC-MIB", "atmTrafficDerivedServCategory"))
)
if mibBuilder.loadTexts:
    ciscoAtmTrafficTableExtMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmTrafficTableExtMIBGroup.setDescription("A collection of objects which provide extensions to the ATM Traffic Parameter Descriptor Table.")

ciscoAtmTrafficNmsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3, 2, 2)
)
ciscoAtmTrafficNmsGroup.setObjects(
    ("CISCO-ATM-TRAFFIC-MIB", "atmTrafficDescriptorName")
)
if mibBuilder.loadTexts:
    ciscoAtmTrafficNmsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmTrafficNmsGroup.setDescription("A collection of objects which provide additional information for a management system.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmTrafficExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3, 1, 1)
)
ciscoAtmTrafficExtMIBCompliance.setObjects(
    ("CISCO-ATM-TRAFFIC-MIB", "ciscoAtmTrafficTableExtMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIBCompliance.setDescription("The compliance statement for the Cisco ATM Traffic Extension MIB.")

ciscoAtmTrafficExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 11, 3, 1, 2)
)
ciscoAtmTrafficExtMIBComplianceRev1.setObjects(
      *(("CISCO-ATM-TRAFFIC-MIB", "ciscoAtmTrafficTableExtMIBGroup"),
        ("CISCO-ATM-TRAFFIC-MIB", "ciscoAtmTrafficNmsGroup"))
)
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmTrafficExtMIBComplianceRev1.setDescription("The compliance statement for the Cisco ATM Traffic Extension MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-TRAFFIC-MIB",
    **{"ciscoAtmTrafficExtMIB": ciscoAtmTrafficExtMIB,
       "ciscoAtmTrafficExtMIBObjects": ciscoAtmTrafficExtMIBObjects,
       "ciscoAtmTrafficTypeExt": ciscoAtmTrafficTypeExt,
       "atmNoClpNoScrCdvt": atmNoClpNoScrCdvt,
       "atmClpScrMbsCdvt": atmClpScrMbsCdvt,
       "atmNoClpScrMbsCdvt": atmNoClpScrMbsCdvt,
       "atmNoClpMcr": atmNoClpMcr,
       "atmNoClpMcrCdvt": atmNoClpMcrCdvt,
       "ciscoAtmTrafficTableExt": ciscoAtmTrafficTableExt,
       "atmTrafficDescrParamExtTable": atmTrafficDescrParamExtTable,
       "atmTrafficDescrParamExtEntry": atmTrafficDescrParamExtEntry,
       "atmTrafficExplicitServCategory": atmTrafficExplicitServCategory,
       "atmTrafficDerivedServCategory": atmTrafficDerivedServCategory,
       "atmTrafficDescriptorName": atmTrafficDescriptorName,
       "ciscoAtmTrafficExtMIBConformance": ciscoAtmTrafficExtMIBConformance,
       "ciscoAtmTrafficExtMIBCompliances": ciscoAtmTrafficExtMIBCompliances,
       "ciscoAtmTrafficExtMIBCompliance": ciscoAtmTrafficExtMIBCompliance,
       "ciscoAtmTrafficExtMIBComplianceRev1": ciscoAtmTrafficExtMIBComplianceRev1,
       "ciscoAtmTrafficExtMIBGroups": ciscoAtmTrafficExtMIBGroups,
       "ciscoAtmTrafficTableExtMIBGroup": ciscoAtmTrafficTableExtMIBGroup,
       "ciscoAtmTrafficNmsGroup": ciscoAtmTrafficNmsGroup}
)
