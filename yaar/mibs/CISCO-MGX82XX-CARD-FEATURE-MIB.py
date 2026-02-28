# SNMP MIB module (CISCO-MGX82XX-CARD-FEATURE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-CARD-FEATURE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:31 2026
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

(cardSpecific,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "cardSpecific")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoMgx82xxCardFeatureMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 74)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxCardFeatureMIB.setRevisions(
        ("2003-05-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxCardFeatureMIB.setLastUpdated("200305050000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxCardFeatureMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxCardFeatureMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxCardFeatureMIB.setDescription("The MIB module which describes the features supported in MGX82XX products. This MIB Module provides the features supported in Controller Cards in MGX8250 and MGX8220. Terminologies used: PXM : Processor Switch Module. This is controller card in MGX8250. ASC : AXIS Shelf Controller. This is controller card in MGX8220. VSI : Virtual Switch Interface, a hardware-independent switch control protocol. This allows a Switch to be controlled by a multiple controllers such as PNNI, MPLS. These control planes can be internal or external to the switch.The VSI interface defines the messages and associated functions which allow communication between the controller and the switch.This interface is expected to support all types of connections (voice,data,frame relay,ATM) for PVCs, SPVCs and SVCs. Controller - Software ( and possibly hardware) which manages topology and network resources and performs VSI Master function. This performs source routing for end-to-end SVCs, including general call acceptance GCAC,setup calls with other controllers. PNNI and MPLS are examples of controllers.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AscFeatures_ObjectIdentity = ObjectIdentity
ascFeatures = _AscFeatures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 5)
)


class _RedundancyAllowed_Type(Integer32):
    """Custom type redundancyAllowed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("redNotAllowed", 1),
          ("redAllowed", 2))
    )


_RedundancyAllowed_Type.__name__ = "Integer32"
_RedundancyAllowed_Object = MibScalar
redundancyAllowed = _RedundancyAllowed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 5, 1),
    _RedundancyAllowed_Type()
)
redundancyAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    redundancyAllowed.setStatus("current")
if mibBuilder.loadTexts:
    redundancyAllowed.setDescription("This object identifies whether redundancy is allowed in MGX82XX shelf.")
_PxmFeatures_ObjectIdentity = ObjectIdentity
pxmFeatures = _PxmFeatures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 15)
)


class _VsiControllersAllowed_Type(Integer32):
    """Custom type vsiControllersAllowed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_VsiControllersAllowed_Type.__name__ = "Integer32"
_VsiControllersAllowed_Object = MibScalar
vsiControllersAllowed = _VsiControllersAllowed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 15, 1),
    _VsiControllersAllowed_Type()
)
vsiControllersAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiControllersAllowed.setStatus("current")
if mibBuilder.loadTexts:
    vsiControllersAllowed.setDescription("This respesents bit map of the VSI Controllers supported. The bit positions are : BIT 0 - PAR(Portable AutoRoute Controller) BIT 1 - PNNI(Private network to network Interface) BIT 2 - TAG(Tag Switching or MPLS Controller) (e.g. A value of 1 in BIT 0 indicates the presence of PAR ) Remaining bits are set to 0.")


class _ApsCardAttributes_Type(Integer32):
    """Custom type apsCardAttributes based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ApsCardAttributes_Type.__name__ = "Integer32"
_ApsCardAttributes_Object = MibScalar
apsCardAttributes = _ApsCardAttributes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 15, 2),
    _ApsCardAttributes_Type()
)
apsCardAttributes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apsCardAttributes.setStatus("current")
if mibBuilder.loadTexts:
    apsCardAttributes.setDescription("This respesents bit map of the APS card attributes supported. The bit position supported are: BITs 0, 1 - unused BIT 2 - APS standard protocol configured (1 = TRUE ; 0 = FALSE) BIT 3, 4 ,5 - unused BIT 6 - Card HW supports APS 1+1 on two cards (1 = TRUE ; 0 = FALSE) BIT 7 - Card FW supports APS (1 = TRUE ; 0 = FALSE) Remaining bits are set to 0.")


class _TrkCACEnable_Type(Integer32):
    """Custom type trkCACEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_TrkCACEnable_Type.__name__ = "Integer32"
_TrkCACEnable_Object = MibScalar
trkCACEnable = _TrkCACEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 15, 3),
    _TrkCACEnable_Type()
)
trkCACEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    trkCACEnable.setStatus("current")
if mibBuilder.loadTexts:
    trkCACEnable.setDescription("This MIB variable allows to add a new connection on the feeder trunk even if it is over-subscribed.")


class _PxmCardCacMode_Type(Integer32):
    """Custom type pxmCardCacMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pcrBasedCac", 1),
          ("scrBasedCac", 2))
    )


_PxmCardCacMode_Type.__name__ = "Integer32"
_PxmCardCacMode_Object = MibScalar
pxmCardCacMode = _PxmCardCacMode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 15, 4),
    _PxmCardCacMode_Type()
)
pxmCardCacMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pxmCardCacMode.setStatus("current")
if mibBuilder.loadTexts:
    pxmCardCacMode.setDescription("This object identifies the CAC mode set on a card. If this is set to pcrBasedCAC(1) then the CAC calculations will be done based on PCR on the connection. If this set to scrBasedCAC(2) then the CAC calculations are done based on the scr of the connections. This will be applicable only if CAC is enabled (i.e trkCACEnable is set to enable(2)).")
_CoreCardCommands_ObjectIdentity = ObjectIdentity
coreCardCommands = _CoreCardCommands_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 20)
)


class _SwitchCoreCard_Type(Integer32):
    """Custom type switchCoreCard based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 1),
          ("doswitchcc", 2),
          ("instswitchcc", 3),
          ("fallbackswitchcc", 4))
    )


_SwitchCoreCard_Type.__name__ = "Integer32"
_SwitchCoreCard_Object = MibScalar
switchCoreCard = _SwitchCoreCard_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 20, 1),
    _SwitchCoreCard_Type()
)
switchCoreCard.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    switchCoreCard.setStatus("current")
if mibBuilder.loadTexts:
    switchCoreCard.setDescription("This object is used for performing switchover of core card set. The core card set includes Controller Card and Service Redundancy Module(SRM). The possible values are : noAction (1): No operation doswitchcc (2): Perform switchover operation instswitchcc (3): Perform switchover operation fallbackswitchcc(4): ")
_CmCardFeatureMIBConformance_ObjectIdentity = ObjectIdentity
cmCardFeatureMIBConformance = _CmCardFeatureMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2)
)
_CmCardFeatureMIBGroups_ObjectIdentity = ObjectIdentity
cmCardFeatureMIBGroups = _CmCardFeatureMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2, 1)
)
_CmCardFeatureMIBCompliances_ObjectIdentity = ObjectIdentity
cmCardFeatureMIBCompliances = _CmCardFeatureMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2, 2)
)

# Managed Objects groups

cmPxmCardFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2, 1, 1)
)
cmPxmCardFeatureGroup.setObjects(
      *(("CISCO-MGX82XX-CARD-FEATURE-MIB", "vsiControllersAllowed"),
        ("CISCO-MGX82XX-CARD-FEATURE-MIB", "apsCardAttributes"),
        ("CISCO-MGX82XX-CARD-FEATURE-MIB", "trkCACEnable"),
        ("CISCO-MGX82XX-CARD-FEATURE-MIB", "pxmCardCacMode"))
)
if mibBuilder.loadTexts:
    cmPxmCardFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPxmCardFeatureGroup.setDescription("The collection of objects which are used to represent Processor Module(PXM) Features.")

cmAscCardFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2, 1, 2)
)
cmAscCardFeatureGroup.setObjects(
    ("CISCO-MGX82XX-CARD-FEATURE-MIB", "redundancyAllowed")
)
if mibBuilder.loadTexts:
    cmAscCardFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmAscCardFeatureGroup.setDescription("The collection of objects which are used to represent Axis Shelf Controller(ASC) Features.")

cmCoreCardFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2, 1, 3)
)
cmCoreCardFeatureGroup.setObjects(
    ("CISCO-MGX82XX-CARD-FEATURE-MIB", "switchCoreCard")
)
if mibBuilder.loadTexts:
    cmCoreCardFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmCoreCardFeatureGroup.setDescription("The collection of objects which are used to represent core card related objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmCardFeatureCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 74, 2, 2, 1)
)
cmCardFeatureCompliance.setObjects(
      *(("CISCO-MGX82XX-CARD-FEATURE-MIB", "cmPxmCardFeatureGroup"),
        ("CISCO-MGX82XX-CARD-FEATURE-MIB", "cmAscCardFeatureGroup"),
        ("CISCO-MGX82XX-CARD-FEATURE-MIB", "cmCoreCardFeatureGroup"))
)
if mibBuilder.loadTexts:
    cmCardFeatureCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmCardFeatureCompliance.setDescription("The compliance statement for objects related to Frame Relay Ports.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-CARD-FEATURE-MIB",
    **{"ascFeatures": ascFeatures,
       "redundancyAllowed": redundancyAllowed,
       "pxmFeatures": pxmFeatures,
       "vsiControllersAllowed": vsiControllersAllowed,
       "apsCardAttributes": apsCardAttributes,
       "trkCACEnable": trkCACEnable,
       "pxmCardCacMode": pxmCardCacMode,
       "coreCardCommands": coreCardCommands,
       "switchCoreCard": switchCoreCard,
       "ciscoMgx82xxCardFeatureMIB": ciscoMgx82xxCardFeatureMIB,
       "cmCardFeatureMIBConformance": cmCardFeatureMIBConformance,
       "cmCardFeatureMIBGroups": cmCardFeatureMIBGroups,
       "cmPxmCardFeatureGroup": cmPxmCardFeatureGroup,
       "cmAscCardFeatureGroup": cmAscCardFeatureGroup,
       "cmCoreCardFeatureGroup": cmCoreCardFeatureGroup,
       "cmCardFeatureMIBCompliances": cmCardFeatureMIBCompliances,
       "cmCardFeatureCompliance": cmCardFeatureCompliance}
)
