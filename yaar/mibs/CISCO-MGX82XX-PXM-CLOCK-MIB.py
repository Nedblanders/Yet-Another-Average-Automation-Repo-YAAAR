# SNMP MIB module (CISCO-MGX82XX-PXM-CLOCK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-PXM-CLOCK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:47 2026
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

ciscoMgx82xxPxmClockMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 72)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxPxmClockMIB.setRevisions(
        ("2003-05-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxPxmClockMIB.setLastUpdated("200305270000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxPxmClockMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxPxmClockMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxPxmClockMIB.setDescription("The MIB module to describe the clock configuration in Processor Switch Module(PXM) in MGX82xx product. Back cards supported for PXM1: PXM-UI : T1 Clock port, E1 Clock Port PXM-UI-S3 : External Clock1 for T1/E1 Clock input.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CmpClockConnectorType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("rj45Type", 1),
          ("smbType", 2))
    )

    if mibBuilder.loadTexts:
        description = "Represents the connector type for the clock device. rj45Type(1): RJ-45 Connector. This is for T1/E1 clock input. smbType (2): SMB Connector. This is for E1 clock input."


class CmpClockSourceType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("pxmInbandClock1", 1),
          ("pxmServiceModuleClock1", 2),
          ("pxmTopSRMClock", 3),
          ("pxmExternalClock", 4),
          ("pxmInbandClock2", 5),
          ("pxmServiceModuleClock2", 6),
          ("pxmBottomSRMClock", 7),
          ("pxmInternalOscillator", 8),
          ("pxmExternalClock2", 9))
    )

    if mibBuilder.loadTexts:
        description = "This object identifies the source of the Mux Clock on PXM card. pxmInbandClock1 (1), pxmInbandClock2 (5): clock is derived from physical line pxmServiceModuleClock1(2), pxmServiceModuleClock2(6): clock is derived from service module. pxmTopSRMClock (3), pxmBottomSRMClock (7): clock is derived from SRM module. pxmExternalClock(4), pxmExternalClock2(9) :clock is derived from the port. pxmInternalOscillator (8): clock is derived from internal oscillator."


class CmpCurrentClock(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("secondary", 2),
          ("intOscillator", 3))
    )

    if mibBuilder.loadTexts:
        description = "This TEXTUAL Convention represents the clock source currently selected for PXM card. primary(1): The primary clock source is described by pxmPrimaryMuxClockSource secondary(2): The secondary clock source is described by pxmSecondaryMuxClockSource. intOscillator(3): Current clock is internal oscillator."


class CmpClockExistence(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("clkNotPresent", 1),
          ("clkPresent", 2))
    )

    if mibBuilder.loadTexts:
        description = "This TEXTUAL Convention represents the existence of the clock source. clkNotPresent (1): The T1/E1 external clock not present. clkPresent (2): The T1/E1 external clock present."


class CmpClockImpedance(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ohms75", 1),
          ("ohms100", 2),
          ("ohms120", 3))
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention provides the impedance on external clock input on PXM-UI-S3 back card."


# MIB Managed Objects in the order of their OIDs

_PxmClockConfig_ObjectIdentity = ObjectIdentity
pxmClockConfig = _PxmClockConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16)
)
_PxmPrimaryMuxClockSource_Type = CmpClockSourceType
_PxmPrimaryMuxClockSource_Object = MibScalar
pxmPrimaryMuxClockSource = _PxmPrimaryMuxClockSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 1),
    _PxmPrimaryMuxClockSource_Type()
)
pxmPrimaryMuxClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmPrimaryMuxClockSource.setStatus("current")
if mibBuilder.loadTexts:
    pxmPrimaryMuxClockSource.setDescription("This object identifies the source of the Primary Mux Clock for PXM card.")


class _PxmPrimaryInbandClockSourceLineNumber_Type(Integer32):
    """Custom type pxmPrimaryInbandClockSourceLineNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_PxmPrimaryInbandClockSourceLineNumber_Type.__name__ = "Integer32"
_PxmPrimaryInbandClockSourceLineNumber_Object = MibScalar
pxmPrimaryInbandClockSourceLineNumber = _PxmPrimaryInbandClockSourceLineNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 2),
    _PxmPrimaryInbandClockSourceLineNumber_Type()
)
pxmPrimaryInbandClockSourceLineNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmPrimaryInbandClockSourceLineNumber.setStatus("current")
if mibBuilder.loadTexts:
    pxmPrimaryInbandClockSourceLineNumber.setDescription("This object indicates the inband line number. This is applicable when pxmPrimaryMuxClockSource is pxmInbandClock1(1) or pxmServiceModuleClock2 (5).")


class _PxmPrimarySMClockSourceSlotNumber_Type(Integer32):
    """Custom type pxmPrimarySMClockSourceSlotNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_PxmPrimarySMClockSourceSlotNumber_Type.__name__ = "Integer32"
_PxmPrimarySMClockSourceSlotNumber_Object = MibScalar
pxmPrimarySMClockSourceSlotNumber = _PxmPrimarySMClockSourceSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 3),
    _PxmPrimarySMClockSourceSlotNumber_Type()
)
pxmPrimarySMClockSourceSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmPrimarySMClockSourceSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    pxmPrimarySMClockSourceSlotNumber.setDescription("This object indicates the service module slot number. This is applicable when pxmPrimaryMuxClockSource is pxmServiceModuleClock1(2) or pxmServiceModuleClock2(6).")
_PxmSecondaryMuxClockSource_Type = CmpClockSourceType
_PxmSecondaryMuxClockSource_Object = MibScalar
pxmSecondaryMuxClockSource = _PxmSecondaryMuxClockSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 4),
    _PxmSecondaryMuxClockSource_Type()
)
pxmSecondaryMuxClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmSecondaryMuxClockSource.setStatus("current")
if mibBuilder.loadTexts:
    pxmSecondaryMuxClockSource.setDescription("This object identifies the source of the Secondary Mux Clock for PXM card.")


class _PxmSecondaryInbandClockSourceLineNumber_Type(Integer32):
    """Custom type pxmSecondaryInbandClockSourceLineNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_PxmSecondaryInbandClockSourceLineNumber_Type.__name__ = "Integer32"
_PxmSecondaryInbandClockSourceLineNumber_Object = MibScalar
pxmSecondaryInbandClockSourceLineNumber = _PxmSecondaryInbandClockSourceLineNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 5),
    _PxmSecondaryInbandClockSourceLineNumber_Type()
)
pxmSecondaryInbandClockSourceLineNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmSecondaryInbandClockSourceLineNumber.setStatus("current")
if mibBuilder.loadTexts:
    pxmSecondaryInbandClockSourceLineNumber.setDescription("This object indicates the inband line number. This is applicable when pxmSecondaryMuxClockSource is pxmInbandClock1(1) or pxmServiceModuleClock2 (5).")


class _PxmSecondarySMClockSourceSlotNumber_Type(Integer32):
    """Custom type pxmSecondarySMClockSourceSlotNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_PxmSecondarySMClockSourceSlotNumber_Type.__name__ = "Integer32"
_PxmSecondarySMClockSourceSlotNumber_Object = MibScalar
pxmSecondarySMClockSourceSlotNumber = _PxmSecondarySMClockSourceSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 6),
    _PxmSecondarySMClockSourceSlotNumber_Type()
)
pxmSecondarySMClockSourceSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmSecondarySMClockSourceSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    pxmSecondarySMClockSourceSlotNumber.setDescription("This object indicates the service module slot number. This is applicable when pxmSecondaryMuxClockSource is pxmServiceModuleClock1(2) or pxmServiceModuleClock2(6).")
_PxmCurrentClock_Type = CmpCurrentClock
_PxmCurrentClock_Object = MibScalar
pxmCurrentClock = _PxmCurrentClock_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 7),
    _PxmCurrentClock_Type()
)
pxmCurrentClock.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmCurrentClock.setStatus("current")
if mibBuilder.loadTexts:
    pxmCurrentClock.setDescription("This object represents the clock source currently selected for PXM card. primary(1): The primary clock source is described by pxmPrimaryMuxClockSource secondary(2): The secondary clock source is described by pxmSecondaryMuxClockSource. intOscillator(3): Current clock is internal oscillator.")
_PxmPreviousClock_Type = CmpCurrentClock
_PxmPreviousClock_Object = MibScalar
pxmPreviousClock = _PxmPreviousClock_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 8),
    _PxmPreviousClock_Type()
)
pxmPreviousClock.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmPreviousClock.setStatus("current")
if mibBuilder.loadTexts:
    pxmPreviousClock.setDescription("This object represents the clock source previously selected for PXM card.")
_PxmExtClockPresent_Type = CmpClockExistence
_PxmExtClockPresent_Object = MibScalar
pxmExtClockPresent = _PxmExtClockPresent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 9),
    _PxmExtClockPresent_Type()
)
pxmExtClockPresent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmExtClockPresent.setStatus("current")
if mibBuilder.loadTexts:
    pxmExtClockPresent.setDescription("Status of External T1/E1 Clock on PXM card.")
_PxmExtClkSrcImpedance_Type = CmpClockImpedance
_PxmExtClkSrcImpedance_Object = MibScalar
pxmExtClkSrcImpedance = _PxmExtClkSrcImpedance_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 10),
    _PxmExtClkSrcImpedance_Type()
)
pxmExtClkSrcImpedance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmExtClkSrcImpedance.setStatus("current")
if mibBuilder.loadTexts:
    pxmExtClkSrcImpedance.setDescription("Impedance on external clock input for PXM card.")
_PxmExtClkConnectorType_Type = CmpClockConnectorType
_PxmExtClkConnectorType_Object = MibScalar
pxmExtClkConnectorType = _PxmExtClkConnectorType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 11),
    _PxmExtClkConnectorType_Type()
)
pxmExtClkConnectorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmExtClkConnectorType.setStatus("current")
if mibBuilder.loadTexts:
    pxmExtClkConnectorType.setDescription("This object describes the type of connector available for connecting the external clock source to the PXM.")


class _PxmClkStratumLevel_Type(Integer32):
    """Custom type pxmClkStratumLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("stratumUnknown", 1),
          ("stratumLevel1", 2),
          ("stratumLevel2", 3),
          ("stratumLevel3E", 4),
          ("stratumLevel3", 5),
          ("stratumLevel4", 6),
          ("stratumLevel4E", 7))
    )


_PxmClkStratumLevel_Type.__name__ = "Integer32"
_PxmClkStratumLevel_Object = MibScalar
pxmClkStratumLevel = _PxmClkStratumLevel_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 12),
    _PxmClkStratumLevel_Type()
)
pxmClkStratumLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmClkStratumLevel.setStatus("current")
if mibBuilder.loadTexts:
    pxmClkStratumLevel.setDescription("This object describes the lowest stratum level provided by the interface the external clock source to the PXM back card.")


class _PxmClkErrReason_Type(Integer32):
    """Custom type pxmClkErrReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("goodClk", 1),
          ("unknownReason", 2),
          ("noClkSignal", 3),
          ("freqTooHigh", 4),
          ("freqTooLow", 5),
          ("excessiveJitter", 6),
          ("missingCard", 7),
          ("missingLogicalIf", 8),
          ("noClock", 9))
    )


_PxmClkErrReason_Type.__name__ = "Integer32"
_PxmClkErrReason_Object = MibScalar
pxmClkErrReason = _PxmClkErrReason_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 13),
    _PxmClkErrReason_Type()
)
pxmClkErrReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmClkErrReason.setStatus("current")
if mibBuilder.loadTexts:
    pxmClkErrReason.setDescription("This object gives more information about clock status. The possible values are : goodClk(1) : Clock is good unkownReason(2) : reason not known noClkSignal(3) : Loss of signal(LOS) on clock source freqTooHigh(4) : frequency drifted too high freqTooLow(5) : frequency drifted too low excessiveJitter(6) : jitter has exceeded the tolerance missingCard (7) : no clock hardware found missingLogicalIf(8): Logical Interface missing or not operational noClock (9): No clock.")
_PxmExtClock2Present_Type = CmpClockExistence
_PxmExtClock2Present_Object = MibScalar
pxmExtClock2Present = _PxmExtClock2Present_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 14),
    _PxmExtClock2Present_Type()
)
pxmExtClock2Present.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmExtClock2Present.setStatus("current")
if mibBuilder.loadTexts:
    pxmExtClock2Present.setDescription("This object indicates the status of external T1/E1 Clock on port 2 of PXMUI-S3 back card.")
_PxmExtClk2SrcImpedance_Type = CmpClockImpedance
_PxmExtClk2SrcImpedance_Object = MibScalar
pxmExtClk2SrcImpedance = _PxmExtClk2SrcImpedance_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 15),
    _PxmExtClk2SrcImpedance_Type()
)
pxmExtClk2SrcImpedance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmExtClk2SrcImpedance.setStatus("current")
if mibBuilder.loadTexts:
    pxmExtClk2SrcImpedance.setDescription("This object provides the impedance on external clock input on port 2 of PXMUI-S3 back card.")
_PxmExtClk2ConnectorType_Type = CmpClockConnectorType
_PxmExtClk2ConnectorType_Object = MibScalar
pxmExtClk2ConnectorType = _PxmExtClk2ConnectorType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 16, 16),
    _PxmExtClk2ConnectorType_Type()
)
pxmExtClk2ConnectorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pxmExtClk2ConnectorType.setStatus("current")
if mibBuilder.loadTexts:
    pxmExtClk2ConnectorType.setDescription("This object describes the type of connector available for connecting the external clock source to the port 2 of PXM-UI-S3 back card of PXM.")
_CmpClockMIBConformance_ObjectIdentity = ObjectIdentity
cmpClockMIBConformance = _CmpClockMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2)
)
_CmpClockMIBGroups_ObjectIdentity = ObjectIdentity
cmpClockMIBGroups = _CmpClockMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 1)
)
_CmpClockMIBCompliances_ObjectIdentity = ObjectIdentity
cmpClockMIBCompliances = _CmpClockMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 2)
)

# Managed Objects groups

cmpClockInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 1, 1)
)
cmpClockInfoGroup.setObjects(
      *(("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmCurrentClock"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmPreviousClock"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmClkStratumLevel"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmClkErrReason"))
)
if mibBuilder.loadTexts:
    cmpClockInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmpClockInfoGroup.setDescription("The collection of objects which are used for providing information on PXM Clock configuration.")

cmpPrimaryClockInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 1, 2)
)
cmpPrimaryClockInfoGroup.setObjects(
      *(("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmPrimaryMuxClockSource"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmPrimaryInbandClockSourceLineNumber"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmPrimarySMClockSourceSlotNumber"))
)
if mibBuilder.loadTexts:
    cmpPrimaryClockInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmpPrimaryClockInfoGroup.setDescription("The collection of objects which are used for providing information on Primary Clock configuration.")

cmpSecondaryClockInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 1, 3)
)
cmpSecondaryClockInfoGroup.setObjects(
      *(("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmSecondaryMuxClockSource"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmSecondaryInbandClockSourceLineNumber"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmSecondarySMClockSourceSlotNumber"))
)
if mibBuilder.loadTexts:
    cmpSecondaryClockInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmpSecondaryClockInfoGroup.setDescription("The collection of objects which are used for providing information on Secondary Clock configuration.")

cmpExtClockInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 1, 4)
)
cmpExtClockInfoGroup.setObjects(
      *(("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmExtClockPresent"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmExtClkSrcImpedance"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmExtClkConnectorType"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmExtClock2Present"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmExtClk2SrcImpedance"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "pxmExtClk2ConnectorType"))
)
if mibBuilder.loadTexts:
    cmpExtClockInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmpExtClockInfoGroup.setDescription("The collection of objects which are used for providing general information on PXM Clock configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmpClockCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 72, 2, 2, 1)
)
cmpClockCompliance.setObjects(
      *(("CISCO-MGX82XX-PXM-CLOCK-MIB", "cmpClockInfoGroup"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "cmpPrimaryClockInfoGroup"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "cmpSecondaryClockInfoGroup"),
        ("CISCO-MGX82XX-PXM-CLOCK-MIB", "cmpExtClockInfoGroup"))
)
if mibBuilder.loadTexts:
    cmpClockCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpClockCompliance.setDescription("The compliance statement for objects related to PXM Clock mib.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-PXM-CLOCK-MIB",
    **{"CmpClockConnectorType": CmpClockConnectorType,
       "CmpClockSourceType": CmpClockSourceType,
       "CmpCurrentClock": CmpCurrentClock,
       "CmpClockExistence": CmpClockExistence,
       "CmpClockImpedance": CmpClockImpedance,
       "pxmClockConfig": pxmClockConfig,
       "pxmPrimaryMuxClockSource": pxmPrimaryMuxClockSource,
       "pxmPrimaryInbandClockSourceLineNumber": pxmPrimaryInbandClockSourceLineNumber,
       "pxmPrimarySMClockSourceSlotNumber": pxmPrimarySMClockSourceSlotNumber,
       "pxmSecondaryMuxClockSource": pxmSecondaryMuxClockSource,
       "pxmSecondaryInbandClockSourceLineNumber": pxmSecondaryInbandClockSourceLineNumber,
       "pxmSecondarySMClockSourceSlotNumber": pxmSecondarySMClockSourceSlotNumber,
       "pxmCurrentClock": pxmCurrentClock,
       "pxmPreviousClock": pxmPreviousClock,
       "pxmExtClockPresent": pxmExtClockPresent,
       "pxmExtClkSrcImpedance": pxmExtClkSrcImpedance,
       "pxmExtClkConnectorType": pxmExtClkConnectorType,
       "pxmClkStratumLevel": pxmClkStratumLevel,
       "pxmClkErrReason": pxmClkErrReason,
       "pxmExtClock2Present": pxmExtClock2Present,
       "pxmExtClk2SrcImpedance": pxmExtClk2SrcImpedance,
       "pxmExtClk2ConnectorType": pxmExtClk2ConnectorType,
       "ciscoMgx82xxPxmClockMIB": ciscoMgx82xxPxmClockMIB,
       "cmpClockMIBConformance": cmpClockMIBConformance,
       "cmpClockMIBGroups": cmpClockMIBGroups,
       "cmpClockInfoGroup": cmpClockInfoGroup,
       "cmpPrimaryClockInfoGroup": cmpPrimaryClockInfoGroup,
       "cmpSecondaryClockInfoGroup": cmpSecondaryClockInfoGroup,
       "cmpExtClockInfoGroup": cmpExtClockInfoGroup,
       "cmpClockMIBCompliances": cmpClockMIBCompliances,
       "cmpClockCompliance": cmpClockCompliance}
)
