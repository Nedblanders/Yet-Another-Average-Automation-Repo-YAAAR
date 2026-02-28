# SNMP MIB module (CISCO-ATM-PVCTRAP-EXTN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-PVCTRAP-EXTN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:16 2026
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

(atmInterfaceConfEntry,
 atmVclVci,
 atmVclVpi) = mibBuilder.importSymbols(
    "ATM-MIB",
    "atmInterfaceConfEntry",
    "atmVclVci",
    "atmVclVpi")

(atmIntfCurrentlyFailingPVcls,
 atmIntfPvcFailures) = mibBuilder.importSymbols(
    "CISCO-IETF-ATM2-PVCTRAP-MIB",
    "atmIntfCurrentlyFailingPVcls",
    "atmIntfPvcFailures")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoAtmPvcTrapExtnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97)
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIB.setRevisions(
        ("2003-03-24 00:00",
         "2003-01-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIB.setLastUpdated("200303240000Z")
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIB.setDescription("This MIB Module is a supplement to the CISCO-IETF-ATM2-PVCTRAP-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CatmOAMRecoveryType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              8,
              16,
              32)
        )
    )
    namedValues = NamedValues(
        *(("catmLoopbackOAMRecover", 1),
          ("catmSegmentCCOAMRecover", 2),
          ("catmEndCCOAMRecover", 4),
          ("catmAISRDIOAMRecover", 8),
          ("catmSegAISRDIOAMRecover", 16),
          ("catmEndAISRDIOAMRecover", 32))
    )

    if mibBuilder.loadTexts:
        description = "Enums to indicate different types of OAM recoveries . catmLoopbackOAMRecover - The object in query is Loopback OAM type of recovery. catmSegmentCCOAMRecover - The object in query is Segment CC OAM type of recovery. catmEndCCOAMRecover - The object in query is End-to-End CC OAM type of recovery. catmAISRDIOAMRecover - The object in query is AISRDI OAM type of recovery. catmSegAISRDIOAMRecover - The object in query is Segment AISRDI OAM type of recovery. catmEndAISRDIOAMRecover - The object in query is End AISRDI OAM type of recovery."


class CatmOAMFailureType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              8,
              16,
              32)
        )
    )
    namedValues = NamedValues(
        *(("catmLoopbackOAMFailure", 1),
          ("catmSegmentCCOAMFailure", 2),
          ("catmEndCCOAMFailure", 4),
          ("catmAISRDIOAMFailure", 8),
          ("catmSegAISRDIOAMFailure", 16),
          ("catmEndAISRDIOAMFailure", 32))
    )

    if mibBuilder.loadTexts:
        description = "Enums to indicate different types of OAM recoveries . catmLoopbackOAMFailure - The object in query is Loopback OAM type of failure. catmSegmentCCOAMFailure - The object in query is Segment CC OAM type of failure. catmEndCCOAMFailure - The object in query is End-to-End CC OAM type of failure. catmAISRDIOAMFailure - The object in query is AISRDI OAM type of failure. catmSegAISRDIOAMFailure - The object in query is Segment AISRDI OAM type of failure. catmEndAISRDIOAMFailure - The object in query is End AISRDI OAM type of failure."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmPvcTrapExtnMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmPvcTrapExtnMIBObjects = _CiscoAtmPvcTrapExtnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1)
)
_CatmInterfaceExt2Table_Object = MibTable
catmInterfaceExt2Table = _CatmInterfaceExt2Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1)
)
if mibBuilder.loadTexts:
    catmInterfaceExt2Table.setStatus("current")
if mibBuilder.loadTexts:
    catmInterfaceExt2Table.setDescription("This table contains ATM interface monitoring information not defined in the atmInterfaceConfTable from the ATM-MIB and atmInterfaceExtTable CISCO-IETF-ATM2-PVCTRAP-MIB.")
_CatmInterfaceExt2Entry_Object = MibTableRow
catmInterfaceExt2Entry = _CatmInterfaceExt2Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1)
)
if mibBuilder.loadTexts:
    catmInterfaceExt2Entry.setStatus("current")
if mibBuilder.loadTexts:
    catmInterfaceExt2Entry.setDescription("An entry extends the atmInterfaceConfEntry defined in ATM MIB. Each entry corresponds to an ATM interface.")
_CatmIntfCurrentlyDownToUpPVcls_Type = Gauge32
_CatmIntfCurrentlyDownToUpPVcls_Object = MibTableColumn
catmIntfCurrentlyDownToUpPVcls = _CatmIntfCurrentlyDownToUpPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 1),
    _CatmIntfCurrentlyDownToUpPVcls_Type()
)
catmIntfCurrentlyDownToUpPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurrentlyDownToUpPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurrentlyDownToUpPVcls.setDescription("The current number PVCLs on this interface which changed state to 'up' since the last atmIntPvcUp2Trap was sent.")
_CatmIntfOAMFailedPVcls_Type = Gauge32
_CatmIntfOAMFailedPVcls_Object = MibTableColumn
catmIntfOAMFailedPVcls = _CatmIntfOAMFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 2),
    _CatmIntfOAMFailedPVcls_Type()
)
catmIntfOAMFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfOAMFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfOAMFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the OAM loopback failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurrentOAMFailingPVcls_Type = Gauge32
_CatmIntfCurrentOAMFailingPVcls_Object = MibTableColumn
catmIntfCurrentOAMFailingPVcls = _CatmIntfCurrentOAMFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 3),
    _CatmIntfCurrentOAMFailingPVcls_Type()
)
catmIntfCurrentOAMFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurrentOAMFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurrentOAMFailingPVcls.setDescription("The current number of PVCLs on this interface for which the OAM loop back has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfSegCCOAMFailedPVcls_Type = Gauge32
_CatmIntfSegCCOAMFailedPVcls_Object = MibTableColumn
catmIntfSegCCOAMFailedPVcls = _CatmIntfSegCCOAMFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 4),
    _CatmIntfSegCCOAMFailedPVcls_Type()
)
catmIntfSegCCOAMFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfSegCCOAMFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfSegCCOAMFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the Segment CC OAM failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurSegCCOAMFailingPVcls_Type = Gauge32
_CatmIntfCurSegCCOAMFailingPVcls_Object = MibTableColumn
catmIntfCurSegCCOAMFailingPVcls = _CatmIntfCurSegCCOAMFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 5),
    _CatmIntfCurSegCCOAMFailingPVcls_Type()
)
catmIntfCurSegCCOAMFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurSegCCOAMFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurSegCCOAMFailingPVcls.setDescription("The current number of PVCLs on this interface for which the Segment CC OAM has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfEndCCOAMFailedPVcls_Type = Gauge32
_CatmIntfEndCCOAMFailedPVcls_Object = MibTableColumn
catmIntfEndCCOAMFailedPVcls = _CatmIntfEndCCOAMFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 6),
    _CatmIntfEndCCOAMFailedPVcls_Type()
)
catmIntfEndCCOAMFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfEndCCOAMFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfEndCCOAMFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the End-to-End CC OAM failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurEndCCOAMFailingPVcls_Type = Gauge32
_CatmIntfCurEndCCOAMFailingPVcls_Object = MibTableColumn
catmIntfCurEndCCOAMFailingPVcls = _CatmIntfCurEndCCOAMFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 7),
    _CatmIntfCurEndCCOAMFailingPVcls_Type()
)
catmIntfCurEndCCOAMFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurEndCCOAMFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurEndCCOAMFailingPVcls.setDescription("The current number of PVCLs on this interface for which the End-to-End CC OAM has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfAISRDIOAMFailedPVcls_Type = Gauge32
_CatmIntfAISRDIOAMFailedPVcls_Object = MibTableColumn
catmIntfAISRDIOAMFailedPVcls = _CatmIntfAISRDIOAMFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 8),
    _CatmIntfAISRDIOAMFailedPVcls_Type()
)
catmIntfAISRDIOAMFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfAISRDIOAMFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfAISRDIOAMFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the AIS RDI OAM failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurAISRDIOAMFailingPVcls_Type = Gauge32
_CatmIntfCurAISRDIOAMFailingPVcls_Object = MibTableColumn
catmIntfCurAISRDIOAMFailingPVcls = _CatmIntfCurAISRDIOAMFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 9),
    _CatmIntfCurAISRDIOAMFailingPVcls_Type()
)
catmIntfCurAISRDIOAMFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurAISRDIOAMFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurAISRDIOAMFailingPVcls.setDescription("The current number of PVCLs on this interface for which the AIS RDI OAM has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfAnyOAMFailedPVcls_Type = Gauge32
_CatmIntfAnyOAMFailedPVcls_Object = MibTableColumn
catmIntfAnyOAMFailedPVcls = _CatmIntfAnyOAMFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 10),
    _CatmIntfAnyOAMFailedPVcls_Type()
)
catmIntfAnyOAMFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfAnyOAMFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfAnyOAMFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in any type of OAM failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurAnyOAMFailingPVcls_Type = Gauge32
_CatmIntfCurAnyOAMFailingPVcls_Object = MibTableColumn
catmIntfCurAnyOAMFailingPVcls = _CatmIntfCurAnyOAMFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 11),
    _CatmIntfCurAnyOAMFailingPVcls_Type()
)
catmIntfCurAnyOAMFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurAnyOAMFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurAnyOAMFailingPVcls.setDescription("The current number of PVCLs on this interface for which any of OAM has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfTypeOfOAMFailure_Type = CatmOAMFailureType
_CatmIntfTypeOfOAMFailure_Object = MibTableColumn
catmIntfTypeOfOAMFailure = _CatmIntfTypeOfOAMFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 12),
    _CatmIntfTypeOfOAMFailure_Type()
)
catmIntfTypeOfOAMFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfTypeOfOAMFailure.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfTypeOfOAMFailure.setDescription("Type of OAM failure.")
_CatmIntfOAMRcovedPVcls_Type = Gauge32
_CatmIntfOAMRcovedPVcls_Object = MibTableColumn
catmIntfOAMRcovedPVcls = _CatmIntfOAMRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 13),
    _CatmIntfOAMRcovedPVcls_Type()
)
catmIntfOAMRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfOAMRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfOAMRcovedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the OAM loopback recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurrentOAMRcovingPVcls_Type = Gauge32
_CatmIntfCurrentOAMRcovingPVcls_Object = MibTableColumn
catmIntfCurrentOAMRcovingPVcls = _CatmIntfCurrentOAMRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 14),
    _CatmIntfCurrentOAMRcovingPVcls_Type()
)
catmIntfCurrentOAMRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurrentOAMRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurrentOAMRcovingPVcls.setDescription("The current number of PVCLs on this interface for which the OAM loop back has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmIntfSegCCOAMRcovedPVcls_Type = Gauge32
_CatmIntfSegCCOAMRcovedPVcls_Object = MibTableColumn
catmIntfSegCCOAMRcovedPVcls = _CatmIntfSegCCOAMRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 15),
    _CatmIntfSegCCOAMRcovedPVcls_Type()
)
catmIntfSegCCOAMRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfSegCCOAMRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfSegCCOAMRcovedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the Segment CC OAM recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurSegCCOAMRcovingPVcls_Type = Gauge32
_CatmIntfCurSegCCOAMRcovingPVcls_Object = MibTableColumn
catmIntfCurSegCCOAMRcovingPVcls = _CatmIntfCurSegCCOAMRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 16),
    _CatmIntfCurSegCCOAMRcovingPVcls_Type()
)
catmIntfCurSegCCOAMRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurSegCCOAMRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurSegCCOAMRcovingPVcls.setDescription("The current number of PVCLs on this interface for which the Segment CC OAM has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmIntfEndCCOAMRcovedPVcls_Type = Gauge32
_CatmIntfEndCCOAMRcovedPVcls_Object = MibTableColumn
catmIntfEndCCOAMRcovedPVcls = _CatmIntfEndCCOAMRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 17),
    _CatmIntfEndCCOAMRcovedPVcls_Type()
)
catmIntfEndCCOAMRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfEndCCOAMRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfEndCCOAMRcovedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the End-to-End CC OAM recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurEndCCOAMRcovingPVcls_Type = Gauge32
_CatmIntfCurEndCCOAMRcovingPVcls_Object = MibTableColumn
catmIntfCurEndCCOAMRcovingPVcls = _CatmIntfCurEndCCOAMRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 18),
    _CatmIntfCurEndCCOAMRcovingPVcls_Type()
)
catmIntfCurEndCCOAMRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurEndCCOAMRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurEndCCOAMRcovingPVcls.setDescription("The current number of PVCLs on this interface for which the End-to-End CC OAM has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmIntfAISRDIOAMRcovedPVcls_Type = Gauge32
_CatmIntfAISRDIOAMRcovedPVcls_Object = MibTableColumn
catmIntfAISRDIOAMRcovedPVcls = _CatmIntfAISRDIOAMRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 19),
    _CatmIntfAISRDIOAMRcovedPVcls_Type()
)
catmIntfAISRDIOAMRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfAISRDIOAMRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfAISRDIOAMRcovedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the AIS RDI OAM recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurAISRDIOAMRcovingPVcls_Type = Gauge32
_CatmIntfCurAISRDIOAMRcovingPVcls_Object = MibTableColumn
catmIntfCurAISRDIOAMRcovingPVcls = _CatmIntfCurAISRDIOAMRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 20),
    _CatmIntfCurAISRDIOAMRcovingPVcls_Type()
)
catmIntfCurAISRDIOAMRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurAISRDIOAMRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurAISRDIOAMRcovingPVcls.setDescription("The current number of PVCLs on this interface for which the AIS RDI OAM has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmIntfAnyOAMRcovedPVcls_Type = Gauge32
_CatmIntfAnyOAMRcovedPVcls_Object = MibTableColumn
catmIntfAnyOAMRcovedPVcls = _CatmIntfAnyOAMRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 21),
    _CatmIntfAnyOAMRcovedPVcls_Type()
)
catmIntfAnyOAMRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfAnyOAMRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfAnyOAMRcovedPVcls.setDescription("The total number of PVCLs in this interface which are currently in any type of OAM recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurAnyOAMRcovingPVcls_Type = Gauge32
_CatmIntfCurAnyOAMRcovingPVcls_Object = MibTableColumn
catmIntfCurAnyOAMRcovingPVcls = _CatmIntfCurAnyOAMRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 22),
    _CatmIntfCurAnyOAMRcovingPVcls_Type()
)
catmIntfCurAnyOAMRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurAnyOAMRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurAnyOAMRcovingPVcls.setDescription("The current number of PVCLs on this interface for which any of OAM has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmIntfTypeOfOAMRecover_Type = CatmOAMRecoveryType
_CatmIntfTypeOfOAMRecover_Object = MibTableColumn
catmIntfTypeOfOAMRecover = _CatmIntfTypeOfOAMRecover_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 23),
    _CatmIntfTypeOfOAMRecover_Type()
)
catmIntfTypeOfOAMRecover.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfTypeOfOAMRecover.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfTypeOfOAMRecover.setDescription("Type of OAM Recovered")
_CatmIntfSegAISRDIFailedPVcls_Type = Gauge32
_CatmIntfSegAISRDIFailedPVcls_Object = MibTableColumn
catmIntfSegAISRDIFailedPVcls = _CatmIntfSegAISRDIFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 24),
    _CatmIntfSegAISRDIFailedPVcls_Type()
)
catmIntfSegAISRDIFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfSegAISRDIFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfSegAISRDIFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the Segment AIS RDI OAM failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurSegAISRDIFailingPVcls_Type = Gauge32
_CatmIntfCurSegAISRDIFailingPVcls_Object = MibTableColumn
catmIntfCurSegAISRDIFailingPVcls = _CatmIntfCurSegAISRDIFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 25),
    _CatmIntfCurSegAISRDIFailingPVcls_Type()
)
catmIntfCurSegAISRDIFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurSegAISRDIFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurSegAISRDIFailingPVcls.setDescription("The current number of PVCLs on this interface for which the Segment AIS RDI OAM has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfEndAISRDIFailedPVcls_Type = Gauge32
_CatmIntfEndAISRDIFailedPVcls_Object = MibTableColumn
catmIntfEndAISRDIFailedPVcls = _CatmIntfEndAISRDIFailedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 26),
    _CatmIntfEndAISRDIFailedPVcls_Type()
)
catmIntfEndAISRDIFailedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfEndAISRDIFailedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfEndAISRDIFailedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the End AIS RDI OAM failed condition but the status of each PVCL remain in the 'up' state.")
_CatmIntfCurEndAISRDIFailingPVcls_Type = Gauge32
_CatmIntfCurEndAISRDIFailingPVcls_Object = MibTableColumn
catmIntfCurEndAISRDIFailingPVcls = _CatmIntfCurEndAISRDIFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 27),
    _CatmIntfCurEndAISRDIFailingPVcls_Type()
)
catmIntfCurEndAISRDIFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurEndAISRDIFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurEndAISRDIFailingPVcls.setDescription("The current number of PVCLs on this interface for which the End AIS RDI OAM has failed but the status of each PVCL remain in the 'up' state in the last notification interval.")
_CatmIntfSegAISRDIRcovedPVcls_Type = Gauge32
_CatmIntfSegAISRDIRcovedPVcls_Object = MibTableColumn
catmIntfSegAISRDIRcovedPVcls = _CatmIntfSegAISRDIRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 28),
    _CatmIntfSegAISRDIRcovedPVcls_Type()
)
catmIntfSegAISRDIRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfSegAISRDIRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfSegAISRDIRcovedPVcls.setDescription("The total number of PVCLs in this interface which are currently in the Segment AIS RDI OAM recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurSegAISRDIRcovingPVcls_Type = Gauge32
_CatmIntfCurSegAISRDIRcovingPVcls_Object = MibTableColumn
catmIntfCurSegAISRDIRcovingPVcls = _CatmIntfCurSegAISRDIRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 29),
    _CatmIntfCurSegAISRDIRcovingPVcls_Type()
)
catmIntfCurSegAISRDIRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurSegAISRDIRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurSegAISRDIRcovingPVcls.setDescription("The current number of PVCLs on this interface for which the Segment AIS RDI OAM has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmIntfEndAISRDIRcovedPVcls_Type = Gauge32
_CatmIntfEndAISRDIRcovedPVcls_Object = MibTableColumn
catmIntfEndAISRDIRcovedPVcls = _CatmIntfEndAISRDIRcovedPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 30),
    _CatmIntfEndAISRDIRcovedPVcls_Type()
)
catmIntfEndAISRDIRcovedPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfEndAISRDIRcovedPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfEndAISRDIRcovedPVcls.setDescription("The total number of PVCLs on this interface which are currently in the End AIS RDI OAM recovered condition and the status of each PVCL is in the 'up' state.")
_CatmIntfCurEndAISRDIRcovingPVcls_Type = Gauge32
_CatmIntfCurEndAISRDIRcovingPVcls_Object = MibTableColumn
catmIntfCurEndAISRDIRcovingPVcls = _CatmIntfCurEndAISRDIRcovingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 1, 1, 31),
    _CatmIntfCurEndAISRDIRcovingPVcls_Type()
)
catmIntfCurEndAISRDIRcovingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmIntfCurEndAISRDIRcovingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    catmIntfCurEndAISRDIRcovingPVcls.setDescription("The current number of PVCLs on this interface for which the End AIS RDI OAM has recovered and the status of each PVCL is in the 'up' state in the last notification interval.")
_CatmCurStatChangePVclTable_Object = MibTable
catmCurStatChangePVclTable = _CatmCurStatChangePVclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2)
)
if mibBuilder.loadTexts:
    catmCurStatChangePVclTable.setStatus("current")
if mibBuilder.loadTexts:
    catmCurStatChangePVclTable.setDescription("A table indicating all VCLs for which there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed in the last corresponding PVC notification.")
_CatmCurStatChangePVclEntry_Object = MibTableRow
catmCurStatChangePVclEntry = _CatmCurStatChangePVclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1)
)
catmCurStatChangePVclEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "ATM-MIB", "atmVclVci"),
)
if mibBuilder.loadTexts:
    catmCurStatChangePVclEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmCurStatChangePVclEntry.setDescription("Each entry in the table represents a VCL for which there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed in the last corresponding PVC notification.")
_CatmPVclStatusTransition_Type = Counter32
_CatmPVclStatusTransition_Object = MibTableColumn
catmPVclStatusTransition = _CatmPVclStatusTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 2),
    _CatmPVclStatusTransition_Type()
)
catmPVclStatusTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclStatusTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclStatusTransition.setDescription("The number of state transitions that has happened on this PVCL in the last corresponding notification.")
_CatmPVclStatusChangeStart_Type = TimeStamp
_CatmPVclStatusChangeStart_Object = MibTableColumn
catmPVclStatusChangeStart = _CatmPVclStatusChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 3),
    _CatmPVclStatusChangeStart_Type()
)
catmPVclStatusChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclStatusChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclStatusChangeStart.setDescription("The time stamp at which this PVCL changed state for the first time in the last corresponding notification.")
_CatmPVclStatusChangeEnd_Type = TimeStamp
_CatmPVclStatusChangeEnd_Object = MibTableColumn
catmPVclStatusChangeEnd = _CatmPVclStatusChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 4),
    _CatmPVclStatusChangeEnd_Type()
)
catmPVclStatusChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclStatusChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclStatusChangeEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification.")
_CatmPVclSegCCStatusTransition_Type = Counter32
_CatmPVclSegCCStatusTransition_Object = MibTableColumn
catmPVclSegCCStatusTransition = _CatmPVclSegCCStatusTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 5),
    _CatmPVclSegCCStatusTransition_Type()
)
catmPVclSegCCStatusTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusTransition.setDescription("The number of state transitions that has happened on this PVCL in the last corresponding notification due to Segment CC OAM failure.")
_CatmPVclSegCCStatusChangeStart_Type = TimeStamp
_CatmPVclSegCCStatusChangeStart_Object = MibTableColumn
catmPVclSegCCStatusChangeStart = _CatmPVclSegCCStatusChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 6),
    _CatmPVclSegCCStatusChangeStart_Type()
)
catmPVclSegCCStatusChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusChangeStart.setDescription("The time stamp at which this PVCL changed state for the first time in the last corresponding notification due to Segment CC OAM failure.")
_CatmPVclSegCCStatusChangeEnd_Type = TimeStamp
_CatmPVclSegCCStatusChangeEnd_Object = MibTableColumn
catmPVclSegCCStatusChangeEnd = _CatmPVclSegCCStatusChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 7),
    _CatmPVclSegCCStatusChangeEnd_Type()
)
catmPVclSegCCStatusChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusChangeEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification due to Segment CC OAM failure.")
_CatmPVclEndCCStatusTransition_Type = Counter32
_CatmPVclEndCCStatusTransition_Object = MibTableColumn
catmPVclEndCCStatusTransition = _CatmPVclEndCCStatusTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 8),
    _CatmPVclEndCCStatusTransition_Type()
)
catmPVclEndCCStatusTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusTransition.setDescription("The number of state transitions that has happened on this PVCL in the last corresponding notification due to End CC OAM failure.")
_CatmPVclEndCCStatusChangeStart_Type = TimeStamp
_CatmPVclEndCCStatusChangeStart_Object = MibTableColumn
catmPVclEndCCStatusChangeStart = _CatmPVclEndCCStatusChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 9),
    _CatmPVclEndCCStatusChangeStart_Type()
)
catmPVclEndCCStatusChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusChangeStart.setDescription("The time stamp at which this PVCL changed state for the first time in the last corresponding notification due to End CC OAM failure.")
_CatmPVclEndCCStatusChangeEnd_Type = TimeStamp
_CatmPVclEndCCStatusChangeEnd_Object = MibTableColumn
catmPVclEndCCStatusChangeEnd = _CatmPVclEndCCStatusChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 10),
    _CatmPVclEndCCStatusChangeEnd_Type()
)
catmPVclEndCCStatusChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusChangeEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification due to End CC OAM failure.")
_CatmPVclAISRDIStatusTransition_Type = Counter32
_CatmPVclAISRDIStatusTransition_Object = MibTableColumn
catmPVclAISRDIStatusTransition = _CatmPVclAISRDIStatusTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 11),
    _CatmPVclAISRDIStatusTransition_Type()
)
catmPVclAISRDIStatusTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusTransition.setDescription("The number of state transitions that has happened on this PVCL in the last corresponding notification due to AIS RDI OAM failure.")
_CatmPVclAISRDIStatusChangeStart_Type = TimeStamp
_CatmPVclAISRDIStatusChangeStart_Object = MibTableColumn
catmPVclAISRDIStatusChangeStart = _CatmPVclAISRDIStatusChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 12),
    _CatmPVclAISRDIStatusChangeStart_Type()
)
catmPVclAISRDIStatusChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusChangeStart.setDescription("The time stamp at which this PVCL changed state for the first time in the last corresponding notification due to AIS RDI OAM failure.")
_CatmPVclAISRDIStatusChangeEnd_Type = TimeStamp
_CatmPVclAISRDIStatusChangeEnd_Object = MibTableColumn
catmPVclAISRDIStatusChangeEnd = _CatmPVclAISRDIStatusChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 13),
    _CatmPVclAISRDIStatusChangeEnd_Type()
)
catmPVclAISRDIStatusChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusChangeEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification due to AIS RDI OAM failure.")
_CatmPVclCurFailTime_Type = TimeStamp
_CatmPVclCurFailTime_Object = MibTableColumn
catmPVclCurFailTime = _CatmPVclCurFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 14),
    _CatmPVclCurFailTime_Type()
)
catmPVclCurFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclCurFailTime.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclCurFailTime.setDescription("The time stamp at which this PVCL changed state to DOWN last time in the last corresponding notification .")
_CatmPVclPrevRecoverTime_Type = TimeStamp
_CatmPVclPrevRecoverTime_Object = MibTableColumn
catmPVclPrevRecoverTime = _CatmPVclPrevRecoverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 15),
    _CatmPVclPrevRecoverTime_Type()
)
catmPVclPrevRecoverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclPrevRecoverTime.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclPrevRecoverTime.setDescription("The time stamp at which this PVCL changed state to UP last time in the previous corresponding notification .")
_CatmPVclFailureReason_Type = CatmOAMFailureType
_CatmPVclFailureReason_Object = MibTableColumn
catmPVclFailureReason = _CatmPVclFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 16),
    _CatmPVclFailureReason_Type()
)
catmPVclFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclFailureReason.setDescription("Type of OAM failure.")
_CatmPVclSegAISRDIStatTransition_Type = Gauge32
_CatmPVclSegAISRDIStatTransition_Object = MibTableColumn
catmPVclSegAISRDIStatTransition = _CatmPVclSegAISRDIStatTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 17),
    _CatmPVclSegAISRDIStatTransition_Type()
)
catmPVclSegAISRDIStatTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatTransition.setDescription("The number of state transitions that has happened on this PVCL in the last corresponding notification due to Segment AIS RDI OAM failure.")
_CatmPVclSegAISRDIStatChangeStart_Type = TimeStamp
_CatmPVclSegAISRDIStatChangeStart_Object = MibTableColumn
catmPVclSegAISRDIStatChangeStart = _CatmPVclSegAISRDIStatChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 18),
    _CatmPVclSegAISRDIStatChangeStart_Type()
)
catmPVclSegAISRDIStatChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatChangeStart.setDescription("The time stamp at which this PVCL changed state for the first time in the last corresponding notification due to Segment AIS RDI OAM failure.")
_CatmPVclSegAISRDIStatChangeEnd_Type = TimeStamp
_CatmPVclSegAISRDIStatChangeEnd_Object = MibTableColumn
catmPVclSegAISRDIStatChangeEnd = _CatmPVclSegAISRDIStatChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 19),
    _CatmPVclSegAISRDIStatChangeEnd_Type()
)
catmPVclSegAISRDIStatChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatChangeEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification due to Segment AIS RDI OAM failure.")
_CatmPVclEndAISRDIStatTransition_Type = Gauge32
_CatmPVclEndAISRDIStatTransition_Object = MibTableColumn
catmPVclEndAISRDIStatTransition = _CatmPVclEndAISRDIStatTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 20),
    _CatmPVclEndAISRDIStatTransition_Type()
)
catmPVclEndAISRDIStatTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatTransition.setDescription("The number of state transitions that has happened on this PVCL in the last corresponding notification due to End AIS RDI OAM failure.")
_CatmPVclEndAISRDIStatChangeStart_Type = TimeStamp
_CatmPVclEndAISRDIStatChangeStart_Object = MibTableColumn
catmPVclEndAISRDIStatChangeStart = _CatmPVclEndAISRDIStatChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 21),
    _CatmPVclEndAISRDIStatChangeStart_Type()
)
catmPVclEndAISRDIStatChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatChangeStart.setDescription("The time stamp at which this PVCL changed state for the first time in the last corresponding notification due to End AIS RDI OAM failure.")
_CatmPVclEndAISRDIStatChangeEnd_Type = TimeStamp
_CatmPVclEndAISRDIStatChangeEnd_Object = MibTableColumn
catmPVclEndAISRDIStatChangeEnd = _CatmPVclEndAISRDIStatChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 2, 1, 22),
    _CatmPVclEndAISRDIStatChangeEnd_Type()
)
catmPVclEndAISRDIStatChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatChangeEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification due to End AIS RDI OAM failure.")
_CatmStatusChangePVclRangeTable_Object = MibTable
catmStatusChangePVclRangeTable = _CatmStatusChangePVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3)
)
if mibBuilder.loadTexts:
    catmStatusChangePVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmStatusChangePVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed in the same direction in the last corresponding PVC notification .")
_CatmStatusChangePVclRangeEntry_Object = MibTableRow
catmStatusChangePVclRangeEntry = _CatmStatusChangePVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3, 1)
)
catmStatusChangePVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmStatusChangePVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmStatusChangePVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and atmVclOperStatus to have changed in the same direction in the last notification interval.")


class _CatmStatusChangePVclRangeIndex_Type(Integer32):
    """Custom type catmStatusChangePVclRangeIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CatmStatusChangePVclRangeIndex_Type.__name__ = "Integer32"
_CatmStatusChangePVclRangeIndex_Object = MibTableColumn
catmStatusChangePVclRangeIndex = _CatmStatusChangePVclRangeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3, 1, 1),
    _CatmStatusChangePVclRangeIndex_Type()
)
catmStatusChangePVclRangeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    catmStatusChangePVclRangeIndex.setStatus("current")
if mibBuilder.loadTexts:
    catmStatusChangePVclRangeIndex.setDescription("Index to represent different ranges, the first range is indexed by value 0, the second by 1 and so on...")


class _CatmPVclLowerRangeValue_Type(Integer32):
    """Custom type catmPVclLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclLowerRangeValue_Object = MibTableColumn
catmPVclLowerRangeValue = _CatmPVclLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3, 1, 2),
    _CatmPVclLowerRangeValue_Type()
)
catmPVclLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus to have changed in the last corresponding notification due to Loopback OAM failure.")


class _CatmPVclHigherRangeValue_Type(Integer32):
    """Custom type catmPVclHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclHigherRangeValue_Object = MibTableColumn
catmPVclHigherRangeValue = _CatmPVclHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3, 1, 3),
    _CatmPVclHigherRangeValue_Type()
)
catmPVclHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmOperStatus to have changed in the last corresponding notification due to Loopback OAM failure.")
_CatmPVclRangeStatusChangeStart_Type = TimeStamp
_CatmPVclRangeStatusChangeStart_Object = MibTableColumn
catmPVclRangeStatusChangeStart = _CatmPVclRangeStatusChangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3, 1, 4),
    _CatmPVclRangeStatusChangeStart_Type()
)
catmPVclRangeStatusChangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRangeStatusChangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRangeStatusChangeStart.setDescription("The time stamp at which the first PVCL in the range changed state in the last corresponding notification due to Loopback OAM failure.")
_CatmPVclRangeStatusChangeEnd_Type = TimeStamp
_CatmPVclRangeStatusChangeEnd_Object = MibTableColumn
catmPVclRangeStatusChangeEnd = _CatmPVclRangeStatusChangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 3, 1, 5),
    _CatmPVclRangeStatusChangeEnd_Type()
)
catmPVclRangeStatusChangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRangeStatusChangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRangeStatusChangeEnd.setDescription("The time stamp at which the last PVCL in the range changed state in the last corresponding notification due to Loopback OAM failure.")
_CatmSegCCStatusChPVclRangeTable_Object = MibTable
catmSegCCStatusChPVclRangeTable = _CatmSegCCStatusChPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 5)
)
if mibBuilder.loadTexts:
    catmSegCCStatusChPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmSegCCStatusChPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed due to segment CC failure in the same direction in the last PVC corresponding notification .")
_CatmSegCCStatusChPVclRangeEntry_Object = MibTableRow
catmSegCCStatusChPVclRangeEntry = _CatmSegCCStatusChPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 5, 1)
)
catmSegCCStatusChPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmSegCCStatusChPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmSegCCStatusChPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and atmVclOperStatus to have changed due to segment CC failure in the same direction in the last corresponding notification .")


class _CatmPVclSegCCLowerRangeValue_Type(Integer32):
    """Custom type catmPVclSegCCLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegCCLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclSegCCLowerRangeValue_Object = MibTableColumn
catmPVclSegCCLowerRangeValue = _CatmPVclSegCCLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 5, 1, 1),
    _CatmPVclSegCCLowerRangeValue_Type()
)
catmPVclSegCCLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus to have changed in the last corresponding notification due to Segment CC OAM failure.")


class _CatmPVclSegCCHigherRangeValue_Type(Integer32):
    """Custom type catmPVclSegCCHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegCCHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclSegCCHigherRangeValue_Object = MibTableColumn
catmPVclSegCCHigherRangeValue = _CatmPVclSegCCHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 5, 1, 2),
    _CatmPVclSegCCHigherRangeValue_Type()
)
catmPVclSegCCHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmOperStatus to have changed in the last corresponding notification due to Segment CC OAM failure.")
_CatmPVclSegCCRangeStatusChStart_Type = TimeStamp
_CatmPVclSegCCRangeStatusChStart_Object = MibTableColumn
catmPVclSegCCRangeStatusChStart = _CatmPVclSegCCRangeStatusChStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 5, 1, 3),
    _CatmPVclSegCCRangeStatusChStart_Type()
)
catmPVclSegCCRangeStatusChStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusChStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusChStart.setDescription("The time stamp at which the first PVCL in the range changed state in the last corresponding notification due to Segment CC OAM failure.")
_CatmPVclSegCCRangeStatusChEnd_Type = TimeStamp
_CatmPVclSegCCRangeStatusChEnd_Object = MibTableColumn
catmPVclSegCCRangeStatusChEnd = _CatmPVclSegCCRangeStatusChEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 5, 1, 4),
    _CatmPVclSegCCRangeStatusChEnd_Type()
)
catmPVclSegCCRangeStatusChEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusChEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusChEnd.setDescription("The time stamp at which the last PVCL in the range changed state in the last corresponding notification due to Segment CC OAM failure.")
_CatmEndCCStatusChPVclRangeTable_Object = MibTable
catmEndCCStatusChPVclRangeTable = _CatmEndCCStatusChPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 6)
)
if mibBuilder.loadTexts:
    catmEndCCStatusChPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmEndCCStatusChPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed due to End CC failure in the same direction in the last PVC notification interval.")
_CatmEndCCStatusChPVclRangeEntry_Object = MibTableRow
catmEndCCStatusChPVclRangeEntry = _CatmEndCCStatusChPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 6, 1)
)
catmEndCCStatusChPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmEndCCStatusChPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmEndCCStatusChPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and atmVclOperStatus to have changed due to End CC failure in the same direction in the last corresponding notification .")


class _CatmPVclEndCCLowerRangeValue_Type(Integer32):
    """Custom type catmPVclEndCCLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndCCLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclEndCCLowerRangeValue_Object = MibTableColumn
catmPVclEndCCLowerRangeValue = _CatmPVclEndCCLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 6, 1, 1),
    _CatmPVclEndCCLowerRangeValue_Type()
)
catmPVclEndCCLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus to have changed in the last corresponding notification due to End CC OAM failure.")


class _CatmPVclEndCCHigherRangeValue_Type(Integer32):
    """Custom type catmPVclEndCCHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndCCHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclEndCCHigherRangeValue_Object = MibTableColumn
catmPVclEndCCHigherRangeValue = _CatmPVclEndCCHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 6, 1, 2),
    _CatmPVclEndCCHigherRangeValue_Type()
)
catmPVclEndCCHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmOperStatus to have changed in the last corresponding notification due to End CC OAM failure.")
_CatmPVclEndCCRangeStatusChStart_Type = TimeStamp
_CatmPVclEndCCRangeStatusChStart_Object = MibTableColumn
catmPVclEndCCRangeStatusChStart = _CatmPVclEndCCRangeStatusChStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 6, 1, 3),
    _CatmPVclEndCCRangeStatusChStart_Type()
)
catmPVclEndCCRangeStatusChStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusChStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusChStart.setDescription("The time stamp at which the first PVCL in the range changed state in the last corresponding notification due to End CC OAM failure.")
_CatmPVclEndCCRangeStatusChEnd_Type = TimeStamp
_CatmPVclEndCCRangeStatusChEnd_Object = MibTableColumn
catmPVclEndCCRangeStatusChEnd = _CatmPVclEndCCRangeStatusChEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 6, 1, 4),
    _CatmPVclEndCCRangeStatusChEnd_Type()
)
catmPVclEndCCRangeStatusChEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusChEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusChEnd.setDescription("The time stamp at which the last PVCL in the range changed state in the last corresponding notification due to End CC OAM failure.")
_CatmAISRDIStatusChPVclRangeTable_Object = MibTable
catmAISRDIStatusChPVclRangeTable = _CatmAISRDIStatusChPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 7)
)
if mibBuilder.loadTexts:
    catmAISRDIStatusChPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmAISRDIStatusChPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed due to AIS/RDI failure in the same direction in the last corresponding PVC notification.")
_CatmAISRDIStatusChPVclRangeEntry_Object = MibTableRow
catmAISRDIStatusChPVclRangeEntry = _CatmAISRDIStatusChPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 7, 1)
)
catmAISRDIStatusChPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmAISRDIStatusChPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmAISRDIStatusChPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and atmVclOperStatus to have changed due to AIS/RDI failure in the same direction in the last corresponding notification .")


class _CatmPVclAISRDILowerRangeValue_Type(Integer32):
    """Custom type catmPVclAISRDILowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclAISRDILowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclAISRDILowerRangeValue_Object = MibTableColumn
catmPVclAISRDILowerRangeValue = _CatmPVclAISRDILowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 7, 1, 1),
    _CatmPVclAISRDILowerRangeValue_Type()
)
catmPVclAISRDILowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDILowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDILowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus to have changed in the last corresponding notification due to AISRDI OAM failure.")


class _CatmPVclAISRDIHigherRangeValue_Type(Integer32):
    """Custom type catmPVclAISRDIHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclAISRDIHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclAISRDIHigherRangeValue_Object = MibTableColumn
catmPVclAISRDIHigherRangeValue = _CatmPVclAISRDIHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 7, 1, 2),
    _CatmPVclAISRDIHigherRangeValue_Type()
)
catmPVclAISRDIHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmOperStatus to have changed in the last corresponding notification due to AISRDI OAM failure.")
_CatmPVclAISRDIRangeStatusChStart_Type = TimeStamp
_CatmPVclAISRDIRangeStatusChStart_Object = MibTableColumn
catmPVclAISRDIRangeStatusChStart = _CatmPVclAISRDIRangeStatusChStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 7, 1, 3),
    _CatmPVclAISRDIRangeStatusChStart_Type()
)
catmPVclAISRDIRangeStatusChStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusChStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusChStart.setDescription("The time stamp at which the first PVCL in the range changed state in the last corresponding notification due to AISRDI OAM failure.")
_CatmPVclAISRDIRangeStatusChEnd_Type = TimeStamp
_CatmPVclAISRDIRangeStatusChEnd_Object = MibTableColumn
catmPVclAISRDIRangeStatusChEnd = _CatmPVclAISRDIRangeStatusChEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 7, 1, 4),
    _CatmPVclAISRDIRangeStatusChEnd_Type()
)
catmPVclAISRDIRangeStatusChEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusChEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusChEnd.setDescription("The time stamp at which the last PVCL in the range changed state in the last corresponding notification due to AISRDI OAM failure.")
_CatmDownPVclRangeTable_Object = MibTable
catmDownPVclRangeTable = _CatmDownPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8)
)
if mibBuilder.loadTexts:
    catmDownPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmDownPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have detected as Down in the last corresponding PVC notification .")
_CatmDownPVclRangeEntry_Object = MibTableRow
catmDownPVclRangeEntry = _CatmDownPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1)
)
catmDownPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmDownPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmDownPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and atmVclOperStatus to have detected as Down in the last notification interval.")


class _CatmDownPVclLowerRangeValue_Type(Integer32):
    """Custom type catmDownPVclLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmDownPVclLowerRangeValue_Type.__name__ = "Integer32"
_CatmDownPVclLowerRangeValue_Object = MibTableColumn
catmDownPVclLowerRangeValue = _CatmDownPVclLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 1),
    _CatmDownPVclLowerRangeValue_Type()
)
catmDownPVclLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmDownPVclLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmDownPVclLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus has been detected as Down in the corresponding notification .")


class _CatmDownPVclHigherRangeValue_Type(Integer32):
    """Custom type catmDownPVclHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmDownPVclHigherRangeValue_Type.__name__ = "Integer32"
_CatmDownPVclHigherRangeValue_Object = MibTableColumn
catmDownPVclHigherRangeValue = _CatmDownPVclHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 2),
    _CatmDownPVclHigherRangeValue_Type()
)
catmDownPVclHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmDownPVclHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmDownPVclHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmVclOperStatus has been detected as Down in the corresponding notification .")
_CatmDownPVclRangeStart_Type = TimeStamp
_CatmDownPVclRangeStart_Object = MibTableColumn
catmDownPVclRangeStart = _CatmDownPVclRangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 3),
    _CatmDownPVclRangeStart_Type()
)
catmDownPVclRangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmDownPVclRangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmDownPVclRangeStart.setDescription("The time stamp at which the first atmVclOperStatus is detected as Down on any of the PVCLs in the range in the corresponding notification .")
_CatmDownPVclRangeEnd_Type = TimeStamp
_CatmDownPVclRangeEnd_Object = MibTableColumn
catmDownPVclRangeEnd = _CatmDownPVclRangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 4),
    _CatmDownPVclRangeEnd_Type()
)
catmDownPVclRangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmDownPVclRangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmDownPVclRangeEnd.setDescription("The time stamp at which the last atmVclOperStatus is detected as Down on any of the PVCLs in the range in the corresponding notification .")
_CatmPrevUpPVclRangeStart_Type = TimeStamp
_CatmPrevUpPVclRangeStart_Object = MibTableColumn
catmPrevUpPVclRangeStart = _CatmPrevUpPVclRangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 5),
    _CatmPrevUpPVclRangeStart_Type()
)
catmPrevUpPVclRangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPrevUpPVclRangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPrevUpPVclRangeStart.setDescription("The time stamp at which the first atmVclOperStatus is detected as Up on any of the PVCLs in the range in the previous catmIntfPvcUp2Trap notification.")
_CatmPrevUpPVclRangeEnd_Type = TimeStamp
_CatmPrevUpPVclRangeEnd_Object = MibTableColumn
catmPrevUpPVclRangeEnd = _CatmPrevUpPVclRangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 6),
    _CatmPrevUpPVclRangeEnd_Type()
)
catmPrevUpPVclRangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPrevUpPVclRangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPrevUpPVclRangeEnd.setDescription("The time stamp at which the last atmVclOperStatus is detected as Up on any of the PVCLs in the range in the previous catmIntfPvcUp2Trap notification.")
_CatmPVclRangeFailureReason_Type = CatmOAMFailureType
_CatmPVclRangeFailureReason_Object = MibTableColumn
catmPVclRangeFailureReason = _CatmPVclRangeFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 8, 1, 7),
    _CatmPVclRangeFailureReason_Type()
)
catmPVclRangeFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRangeFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRangeFailureReason.setDescription("Type of OAM failure.")
_CatmCurStatusUpPVclTable_Object = MibTable
catmCurStatusUpPVclTable = _CatmCurStatusUpPVclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9)
)
if mibBuilder.loadTexts:
    catmCurStatusUpPVclTable.setStatus("current")
if mibBuilder.loadTexts:
    catmCurStatusUpPVclTable.setDescription("A table indicating all VCLs for which there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed to UP in the last corresponding PVC notification .")
_CatmCurStatusUpPVclEntry_Object = MibTableRow
catmCurStatusUpPVclEntry = _CatmCurStatusUpPVclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1)
)
catmCurStatusUpPVclEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "ATM-MIB", "atmVclVci"),
)
if mibBuilder.loadTexts:
    catmCurStatusUpPVclEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmCurStatusUpPVclEntry.setDescription("Each entry in the table represents a VCL for which there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have changed to UP in the last PVC notification interval.")
_CatmPVclStatusUpTransition_Type = Gauge32
_CatmPVclStatusUpTransition_Object = MibTableColumn
catmPVclStatusUpTransition = _CatmPVclStatusUpTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 1),
    _CatmPVclStatusUpTransition_Type()
)
catmPVclStatusUpTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclStatusUpTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclStatusUpTransition.setDescription("The number of Down to Up state transitions due to OAM loopback recovery that has happened on this PVCL in the last corresponding notification .")
_CatmPVclStatusUpStart_Type = TimeStamp
_CatmPVclStatusUpStart_Object = MibTableColumn
catmPVclStatusUpStart = _CatmPVclStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 2),
    _CatmPVclStatusUpStart_Type()
)
catmPVclStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclStatusUpStart.setDescription("The time stamp at which this PVCL changed state to UP for the first time due to OAM loopback recovery in the last corresponding notification .")
_CatmPVclStatusUpEnd_Type = TimeStamp
_CatmPVclStatusUpEnd_Object = MibTableColumn
catmPVclStatusUpEnd = _CatmPVclStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 3),
    _CatmPVclStatusUpEnd_Type()
)
catmPVclStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclStatusUpEnd.setDescription("The time stamp at which this PVCL changed state to UP for the last time due to OAM loopback recovery in the last corresponding notification .")
_CatmPVclSegCCStatusUpTransition_Type = Gauge32
_CatmPVclSegCCStatusUpTransition_Object = MibTableColumn
catmPVclSegCCStatusUpTransition = _CatmPVclSegCCStatusUpTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 4),
    _CatmPVclSegCCStatusUpTransition_Type()
)
catmPVclSegCCStatusUpTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusUpTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusUpTransition.setDescription("The number of Down to Up state transitions that has happened on this PVCL in the last corresponding notification due to Segment CC OAM recovery.")
_CatmPVclSegCCStatusUpStart_Type = TimeStamp
_CatmPVclSegCCStatusUpStart_Object = MibTableColumn
catmPVclSegCCStatusUpStart = _CatmPVclSegCCStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 5),
    _CatmPVclSegCCStatusUpStart_Type()
)
catmPVclSegCCStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusUpStart.setDescription("The time stamp at which this PVCL changed state to Up for the first time in the last corresponding notification due to Segment CC OAM recovery.")
_CatmPVclSegCCStatusUpEnd_Type = TimeStamp
_CatmPVclSegCCStatusUpEnd_Object = MibTableColumn
catmPVclSegCCStatusUpEnd = _CatmPVclSegCCStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 6),
    _CatmPVclSegCCStatusUpEnd_Type()
)
catmPVclSegCCStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCStatusUpEnd.setDescription("The time stamp of the last state change of this PVCL in the last corresponding notification due to Segment CC OAM recovery.")
_CatmPVclEndCCStatusUpTransition_Type = Gauge32
_CatmPVclEndCCStatusUpTransition_Object = MibTableColumn
catmPVclEndCCStatusUpTransition = _CatmPVclEndCCStatusUpTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 7),
    _CatmPVclEndCCStatusUpTransition_Type()
)
catmPVclEndCCStatusUpTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusUpTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusUpTransition.setDescription("The number of Down to UP state transitions that has happened on this PVCL in the last notification interval due to End CC OAM recovery.")
_CatmPVclEndCCStatusUpStart_Type = TimeStamp
_CatmPVclEndCCStatusUpStart_Object = MibTableColumn
catmPVclEndCCStatusUpStart = _CatmPVclEndCCStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 8),
    _CatmPVclEndCCStatusUpStart_Type()
)
catmPVclEndCCStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusUpStart.setDescription("The time stamp at which this PVCL changed state to Up for the first time in the last corresponding notification due to End CC OAM recovery.")
_CatmPVclEndCCStatusUpEnd_Type = TimeStamp
_CatmPVclEndCCStatusUpEnd_Object = MibTableColumn
catmPVclEndCCStatusUpEnd = _CatmPVclEndCCStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 9),
    _CatmPVclEndCCStatusUpEnd_Type()
)
catmPVclEndCCStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCStatusUpEnd.setDescription("The time stamp at which this PVCL changed state to Up for the last time in the last corresponding notification due to End CC OAM recovery.")
_CatmPVclAISRDIStatusUpTransition_Type = Gauge32
_CatmPVclAISRDIStatusUpTransition_Object = MibTableColumn
catmPVclAISRDIStatusUpTransition = _CatmPVclAISRDIStatusUpTransition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 10),
    _CatmPVclAISRDIStatusUpTransition_Type()
)
catmPVclAISRDIStatusUpTransition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusUpTransition.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusUpTransition.setDescription("The number of Down to Up state transitions that has happened on this PVCL in the last notification interval due to AIS RDI OAM recovery.")
_CatmPVclAISRDIStatusUpStart_Type = TimeStamp
_CatmPVclAISRDIStatusUpStart_Object = MibTableColumn
catmPVclAISRDIStatusUpStart = _CatmPVclAISRDIStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 11),
    _CatmPVclAISRDIStatusUpStart_Type()
)
catmPVclAISRDIStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusUpStart.setDescription("The time stamp at which this PVCL changed state to Up for the first time in the last corresponding notification due to AIS/RDI OAM recovery.")
_CatmPVclAISRDIStatusUpEnd_Type = TimeStamp
_CatmPVclAISRDIStatusUpEnd_Object = MibTableColumn
catmPVclAISRDIStatusUpEnd = _CatmPVclAISRDIStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 12),
    _CatmPVclAISRDIStatusUpEnd_Type()
)
catmPVclAISRDIStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIStatusUpEnd.setDescription("The time stamp at which this PVCL changed state to Up for the last time in the last corresponding notification due to AIS/RDI OAM recovery.")
_CatmPVclCurRecoverTime_Type = TimeStamp
_CatmPVclCurRecoverTime_Object = MibTableColumn
catmPVclCurRecoverTime = _CatmPVclCurRecoverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 13),
    _CatmPVclCurRecoverTime_Type()
)
catmPVclCurRecoverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclCurRecoverTime.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclCurRecoverTime.setDescription("The time stamp at which this PVCL changed state to UP last time in the last corresponding notification .")
_CatmPVclPrevFailTime_Type = TimeStamp
_CatmPVclPrevFailTime_Object = MibTableColumn
catmPVclPrevFailTime = _CatmPVclPrevFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 14),
    _CatmPVclPrevFailTime_Type()
)
catmPVclPrevFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclPrevFailTime.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclPrevFailTime.setDescription("The time stamp at which this PVCL changed state to DOWN last time in the previous corresponding notification .")
_CatmPVclRecoveryReason_Type = CatmOAMRecoveryType
_CatmPVclRecoveryReason_Object = MibTableColumn
catmPVclRecoveryReason = _CatmPVclRecoveryReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 15),
    _CatmPVclRecoveryReason_Type()
)
catmPVclRecoveryReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRecoveryReason.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRecoveryReason.setDescription("Type of OAM Recovered")
_CatmPVclSegAISRDIStatUpTransit_Type = Gauge32
_CatmPVclSegAISRDIStatUpTransit_Object = MibTableColumn
catmPVclSegAISRDIStatUpTransit = _CatmPVclSegAISRDIStatUpTransit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 16),
    _CatmPVclSegAISRDIStatUpTransit_Type()
)
catmPVclSegAISRDIStatUpTransit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatUpTransit.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatUpTransit.setDescription("The number of Down to Up state transitions that has happened on this PVCL in the last notification interval due to Segment AIS RDI OAM recovery.")
_CatmPVclSegAISRDIStatUpStart_Type = TimeStamp
_CatmPVclSegAISRDIStatUpStart_Object = MibTableColumn
catmPVclSegAISRDIStatUpStart = _CatmPVclSegAISRDIStatUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 17),
    _CatmPVclSegAISRDIStatUpStart_Type()
)
catmPVclSegAISRDIStatUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatUpStart.setDescription("The time stamp at which this PVCL changed state to Up for the first time in the last corresponding notification due to Segment AIS/RDI OAM recovery.")
_CatmPVclSegAISRDIStatUpEnd_Type = TimeStamp
_CatmPVclSegAISRDIStatUpEnd_Object = MibTableColumn
catmPVclSegAISRDIStatUpEnd = _CatmPVclSegAISRDIStatUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 18),
    _CatmPVclSegAISRDIStatUpEnd_Type()
)
catmPVclSegAISRDIStatUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIStatUpEnd.setDescription("The time stamp at which this PVCL changed state to Up for the last time in the last corresponding notification due to Segment AIS/RDI OAM recovery.")
_CatmPVclEndAISRDIStatUpTransit_Type = Gauge32
_CatmPVclEndAISRDIStatUpTransit_Object = MibTableColumn
catmPVclEndAISRDIStatUpTransit = _CatmPVclEndAISRDIStatUpTransit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 19),
    _CatmPVclEndAISRDIStatUpTransit_Type()
)
catmPVclEndAISRDIStatUpTransit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatUpTransit.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatUpTransit.setDescription("The number of Down to Up state transitions that has happened on this PVCL in the last notification interval due to End AIS RDI OAM recovery.")
_CatmPVclEndAISRDIStatUpStart_Type = TimeStamp
_CatmPVclEndAISRDIStatUpStart_Object = MibTableColumn
catmPVclEndAISRDIStatUpStart = _CatmPVclEndAISRDIStatUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 20),
    _CatmPVclEndAISRDIStatUpStart_Type()
)
catmPVclEndAISRDIStatUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatUpStart.setDescription("The time stamp at which this PVCL changed state to Up for the first time in the last corresponding notification due to End AIS/RDI OAM recovery.")
_CatmPVclEndAISRDIStatUpEnd_Type = TimeStamp
_CatmPVclEndAISRDIStatUpEnd_Object = MibTableColumn
catmPVclEndAISRDIStatUpEnd = _CatmPVclEndAISRDIStatUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 9, 1, 21),
    _CatmPVclEndAISRDIStatUpEnd_Type()
)
catmPVclEndAISRDIStatUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIStatUpEnd.setDescription("The time stamp at which this PVCL changed state to Up for the last time in the last corresponding notification due to End AIS/RDI OAM recovery.")
_CatmStatusUpPVclRangeTable_Object = MibTable
catmStatusUpPVclRangeTable = _CatmStatusUpPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 10)
)
if mibBuilder.loadTexts:
    catmStatusUpPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmStatusUpPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and loopback OAM status to have detected as recovered in the last corresponding PVC notification .")
_CatmStatusUpPVclRangeEntry_Object = MibTableRow
catmStatusUpPVclRangeEntry = _CatmStatusUpPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 10, 1)
)
catmStatusUpPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmStatusUpPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmStatusUpPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and loopback OAM status to have detected as recovered in the last notification interval.")


class _CatmPVclUpLowerRangeValue_Type(Integer32):
    """Custom type catmPVclUpLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclUpLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclUpLowerRangeValue_Object = MibTableColumn
catmPVclUpLowerRangeValue = _CatmPVclUpLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 10, 1, 1),
    _CatmPVclUpLowerRangeValue_Type()
)
catmPVclUpLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclUpLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclUpLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the Loopback OAM recovery has been detected in the last corresponding notification .")


class _CatmPVclUpHigherRangeValue_Type(Integer32):
    """Custom type catmPVclUpHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclUpHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclUpHigherRangeValue_Object = MibTableColumn
catmPVclUpHigherRangeValue = _CatmPVclUpHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 10, 1, 2),
    _CatmPVclUpHigherRangeValue_Type()
)
catmPVclUpHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclUpHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclUpHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the Loopback OAM recovery has been detected in the last corresponding notification .")
_CatmPVclRangeStatusUpStart_Type = TimeStamp
_CatmPVclRangeStatusUpStart_Object = MibTableColumn
catmPVclRangeStatusUpStart = _CatmPVclRangeStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 10, 1, 3),
    _CatmPVclRangeStatusUpStart_Type()
)
catmPVclRangeStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRangeStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRangeStatusUpStart.setDescription("The time stamp at which the first Loopback OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmPVclRangeStatusUpEnd_Type = TimeStamp
_CatmPVclRangeStatusUpEnd_Object = MibTableColumn
catmPVclRangeStatusUpEnd = _CatmPVclRangeStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 10, 1, 4),
    _CatmPVclRangeStatusUpEnd_Type()
)
catmPVclRangeStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRangeStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRangeStatusUpEnd.setDescription("The time stamp at which the last Loopback OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmSegCCStatusUpPVclRangeTable_Object = MibTable
catmSegCCStatusUpPVclRangeTable = _CatmSegCCStatusUpPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 11)
)
if mibBuilder.loadTexts:
    catmSegCCStatusUpPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmSegCCStatusUpPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and Segment CC OAM status to have detected as recovered in the last corresponding PVC notification .")
_CatmSegCCStatusUpPVclRangeEntry_Object = MibTableRow
catmSegCCStatusUpPVclRangeEntry = _CatmSegCCStatusUpPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 11, 1)
)
catmSegCCStatusUpPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmSegCCStatusUpPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmSegCCStatusUpPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and Segment CC OAM status to have detected as recovered in the last notification interval.")


class _CatmPVclSegCCUpLowerRangeValue_Type(Integer32):
    """Custom type catmPVclSegCCUpLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegCCUpLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclSegCCUpLowerRangeValue_Object = MibTableColumn
catmPVclSegCCUpLowerRangeValue = _CatmPVclSegCCUpLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 11, 1, 1),
    _CatmPVclSegCCUpLowerRangeValue_Type()
)
catmPVclSegCCUpLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCUpLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCUpLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the Segment CC OAM recovery has been detected in the last corresponding notification .")


class _CatmPVclSegCCUpHigherRangeValue_Type(Integer32):
    """Custom type catmPVclSegCCUpHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegCCUpHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclSegCCUpHigherRangeValue_Object = MibTableColumn
catmPVclSegCCUpHigherRangeValue = _CatmPVclSegCCUpHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 11, 1, 2),
    _CatmPVclSegCCUpHigherRangeValue_Type()
)
catmPVclSegCCUpHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCUpHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCUpHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the Segment CC OAM recovery has been detected in the last corresponding notification .")
_CatmPVclSegCCRangeStatusUpStart_Type = TimeStamp
_CatmPVclSegCCRangeStatusUpStart_Object = MibTableColumn
catmPVclSegCCRangeStatusUpStart = _CatmPVclSegCCRangeStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 11, 1, 3),
    _CatmPVclSegCCRangeStatusUpStart_Type()
)
catmPVclSegCCRangeStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusUpStart.setDescription("The time stamp at which the first Segment CC OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmPVclSegCCRangeStatusUpEnd_Type = TimeStamp
_CatmPVclSegCCRangeStatusUpEnd_Object = MibTableColumn
catmPVclSegCCRangeStatusUpEnd = _CatmPVclSegCCRangeStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 11, 1, 4),
    _CatmPVclSegCCRangeStatusUpEnd_Type()
)
catmPVclSegCCRangeStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegCCRangeStatusUpEnd.setDescription("The time stamp at which the last Segment CC OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmEndCCStatusUpPVclRangeTable_Object = MibTable
catmEndCCStatusUpPVclRangeTable = _CatmEndCCStatusUpPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 12)
)
if mibBuilder.loadTexts:
    catmEndCCStatusUpPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmEndCCStatusUpPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and End-to-End CC OAM status to have detected as recovered in the last corresponding PVC notification .")
_CatmEndCCStatusUpPVclRangeEntry_Object = MibTableRow
catmEndCCStatusUpPVclRangeEntry = _CatmEndCCStatusUpPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 12, 1)
)
catmEndCCStatusUpPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmEndCCStatusUpPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmEndCCStatusUpPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and End-to-End CC OAM status to have detected as recovered in the last notification interval.")


class _CatmPVclEndCCUpLowerRangeValue_Type(Integer32):
    """Custom type catmPVclEndCCUpLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndCCUpLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclEndCCUpLowerRangeValue_Object = MibTableColumn
catmPVclEndCCUpLowerRangeValue = _CatmPVclEndCCUpLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 12, 1, 1),
    _CatmPVclEndCCUpLowerRangeValue_Type()
)
catmPVclEndCCUpLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCUpLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCUpLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the End-to-End CC OAM recovery has been detected in the last corresponding notification .")


class _CatmPVclEndCCUpHigherRangeValue_Type(Integer32):
    """Custom type catmPVclEndCCUpHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndCCUpHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclEndCCUpHigherRangeValue_Object = MibTableColumn
catmPVclEndCCUpHigherRangeValue = _CatmPVclEndCCUpHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 12, 1, 2),
    _CatmPVclEndCCUpHigherRangeValue_Type()
)
catmPVclEndCCUpHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCUpHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCUpHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the End-to-End CC OAM recovery has been detected in the last corresponding notification .")
_CatmPVclEndCCRangeStatusUpStart_Type = TimeStamp
_CatmPVclEndCCRangeStatusUpStart_Object = MibTableColumn
catmPVclEndCCRangeStatusUpStart = _CatmPVclEndCCRangeStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 12, 1, 3),
    _CatmPVclEndCCRangeStatusUpStart_Type()
)
catmPVclEndCCRangeStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusUpStart.setDescription("The time stamp at which the first End-to-End CC OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmPVclEndCCRangeStatusUpEnd_Type = TimeStamp
_CatmPVclEndCCRangeStatusUpEnd_Object = MibTableColumn
catmPVclEndCCRangeStatusUpEnd = _CatmPVclEndCCRangeStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 12, 1, 4),
    _CatmPVclEndCCRangeStatusUpEnd_Type()
)
catmPVclEndCCRangeStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndCCRangeStatusUpEnd.setDescription("The time stamp at which the last End-to-End CC OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmAISRDIStatusUpPVclRangeTable_Object = MibTable
catmAISRDIStatusUpPVclRangeTable = _CatmAISRDIStatusUpPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 13)
)
if mibBuilder.loadTexts:
    catmAISRDIStatusUpPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmAISRDIStatusUpPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and AISRDI OAM status to have detected as recovered in the last corresponding PVC notification .")
_CatmAISRDIStatusUpPVclRangeEntry_Object = MibTableRow
catmAISRDIStatusUpPVclRangeEntry = _CatmAISRDIStatusUpPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 13, 1)
)
catmAISRDIStatusUpPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmAISRDIStatusUpPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmAISRDIStatusUpPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and AISRDI OAM status to have detected as recovered in the last notification interval.")


class _CatmPVclAISRDIUpLowerRangeValue_Type(Integer32):
    """Custom type catmPVclAISRDIUpLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclAISRDIUpLowerRangeValue_Type.__name__ = "Integer32"
_CatmPVclAISRDIUpLowerRangeValue_Object = MibTableColumn
catmPVclAISRDIUpLowerRangeValue = _CatmPVclAISRDIUpLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 13, 1, 1),
    _CatmPVclAISRDIUpLowerRangeValue_Type()
)
catmPVclAISRDIUpLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIUpLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIUpLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the AISRDI OAM recovery has been detected in the last corresponding notification .")


class _CatmPVclAISRDIUpHigherRangeValue_Type(Integer32):
    """Custom type catmPVclAISRDIUpHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclAISRDIUpHigherRangeValue_Type.__name__ = "Integer32"
_CatmPVclAISRDIUpHigherRangeValue_Object = MibTableColumn
catmPVclAISRDIUpHigherRangeValue = _CatmPVclAISRDIUpHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 13, 1, 2),
    _CatmPVclAISRDIUpHigherRangeValue_Type()
)
catmPVclAISRDIUpHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIUpHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIUpHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the AISRDI OAM recovery has been detected in the last corresponding notification .")
_CatmPVclAISRDIRangeStatusUpStart_Type = TimeStamp
_CatmPVclAISRDIRangeStatusUpStart_Object = MibTableColumn
catmPVclAISRDIRangeStatusUpStart = _CatmPVclAISRDIRangeStatusUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 13, 1, 3),
    _CatmPVclAISRDIRangeStatusUpStart_Type()
)
catmPVclAISRDIRangeStatusUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusUpStart.setDescription("The time stamp at which the first AISRDI OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmPVclAISRDIRangeStatusUpEnd_Type = TimeStamp
_CatmPVclAISRDIRangeStatusUpEnd_Object = MibTableColumn
catmPVclAISRDIRangeStatusUpEnd = _CatmPVclAISRDIRangeStatusUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 13, 1, 4),
    _CatmPVclAISRDIRangeStatusUpEnd_Type()
)
catmPVclAISRDIRangeStatusUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclAISRDIRangeStatusUpEnd.setDescription("The time stamp at which the last AISRDI OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmUpPVclRangeTable_Object = MibTable
catmUpPVclRangeTable = _CatmUpPVclRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14)
)
if mibBuilder.loadTexts:
    catmUpPVclRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmUpPVclRangeTable.setDescription("A table indicating more than one VCLs in a consecutive range and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and atmVclOperStatus to have detected as Up in the last corresponding PVC notification .")
_CatmUpPVclRangeEntry_Object = MibTableRow
catmUpPVclRangeEntry = _CatmUpPVclRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1)
)
catmUpPVclRangeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmUpPVclRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmUpPVclRangeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of 'pvc' and atmVclOperStatus to have detected as Up in the last notification interval.")


class _CatmUpPVclLowerRangeValue_Type(Integer32):
    """Custom type catmUpPVclLowerRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmUpPVclLowerRangeValue_Type.__name__ = "Integer32"
_CatmUpPVclLowerRangeValue_Object = MibTableColumn
catmUpPVclLowerRangeValue = _CatmUpPVclLowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 1),
    _CatmUpPVclLowerRangeValue_Type()
)
catmUpPVclLowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmUpPVclLowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmUpPVclLowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus has been detected as Up in the corresponding notification .")


class _CatmUpPVclHigherRangeValue_Type(Integer32):
    """Custom type catmUpPVclHigherRangeValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmUpPVclHigherRangeValue_Type.__name__ = "Integer32"
_CatmUpPVclHigherRangeValue_Object = MibTableColumn
catmUpPVclHigherRangeValue = _CatmUpPVclHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 2),
    _CatmUpPVclHigherRangeValue_Type()
)
catmUpPVclHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmUpPVclHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmUpPVclHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmVclOperStatus has been detected as Up in the corresponding notification .")
_CatmUpPVclRangeStart_Type = TimeStamp
_CatmUpPVclRangeStart_Object = MibTableColumn
catmUpPVclRangeStart = _CatmUpPVclRangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 3),
    _CatmUpPVclRangeStart_Type()
)
catmUpPVclRangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmUpPVclRangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmUpPVclRangeStart.setDescription("The time stamp at which the first atmVclOperStatus is detected as Up on any of the PVCLs in the range in the corresponding notification .")
_CatmUpPVclRangeEnd_Type = TimeStamp
_CatmUpPVclRangeEnd_Object = MibTableColumn
catmUpPVclRangeEnd = _CatmUpPVclRangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 4),
    _CatmUpPVclRangeEnd_Type()
)
catmUpPVclRangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmUpPVclRangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmUpPVclRangeEnd.setDescription("The time stamp at which the last atmVclOperStatus is detected as Up on any of the PVCLs in the range in the corresponding notification .")
_CatmPrevDownPVclRangeStart_Type = TimeStamp
_CatmPrevDownPVclRangeStart_Object = MibTableColumn
catmPrevDownPVclRangeStart = _CatmPrevDownPVclRangeStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 5),
    _CatmPrevDownPVclRangeStart_Type()
)
catmPrevDownPVclRangeStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPrevDownPVclRangeStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPrevDownPVclRangeStart.setDescription("The time stamp at which the first atmVclOperStatus is detected as Down on any of the PVCLs in the range in the previous catmIntfPvcDownTrap notification.")
_CatmPrevDownPVclRangeEnd_Type = TimeStamp
_CatmPrevDownPVclRangeEnd_Object = MibTableColumn
catmPrevDownPVclRangeEnd = _CatmPrevDownPVclRangeEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 6),
    _CatmPrevDownPVclRangeEnd_Type()
)
catmPrevDownPVclRangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPrevDownPVclRangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPrevDownPVclRangeEnd.setDescription("The time stamp at which the last atmVclOperStatus is detected as Down on any of the PVCLs in the range in the previous catmIntfPvcDownTrap notification.")
_CatmPVclRangeRecoveryReason_Type = CatmOAMRecoveryType
_CatmPVclRangeRecoveryReason_Object = MibTableColumn
catmPVclRangeRecoveryReason = _CatmPVclRangeRecoveryReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 14, 1, 7),
    _CatmPVclRangeRecoveryReason_Type()
)
catmPVclRangeRecoveryReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclRangeRecoveryReason.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclRangeRecoveryReason.setDescription("Type of OAM Recovered")
_CatmSegAISRDIStatChPVclRngeTable_Object = MibTable
catmSegAISRDIStatChPVclRngeTable = _CatmSegAISRDIStatChPVclRngeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 15)
)
if mibBuilder.loadTexts:
    catmSegAISRDIStatChPVclRngeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmSegAISRDIStatChPVclRngeTable.setDescription("This table lists the range of configured PVCs for which segment AIS/RDI failure is detected and which are in the segment AIS/RDI failed state. It also gives the information about the timestamp at which the the first and last segment AIS/RDI failure is detected for the range of PVCs.")
_CatmSegAISRDIStatChPVclRngeEntry_Object = MibTableRow
catmSegAISRDIStatChPVclRngeEntry = _CatmSegAISRDIStatChPVclRngeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 15, 1)
)
catmSegAISRDIStatChPVclRngeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmSegAISRDIStatChPVclRngeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmSegAISRDIStatChPVclRngeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of PVC and segment AIS/RDI OAM status to have detected as failed and is presently in the segment AIS/RDI failed state.")


class _CatmPVclSegAISRDILowerRangeValue_Type(Unsigned32):
    """Custom type catmPVclSegAISRDILowerRangeValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegAISRDILowerRangeValue_Type.__name__ = "Unsigned32"
_CatmPVclSegAISRDILowerRangeValue_Object = MibTableColumn
catmPVclSegAISRDILowerRangeValue = _CatmPVclSegAISRDILowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 15, 1, 1),
    _CatmPVclSegAISRDILowerRangeValue_Type()
)
catmPVclSegAISRDILowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDILowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDILowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus to have changed in the last corresponding notification due to Segment AISRDI OAM failure.")


class _CatmPVclSegAISRDIHigherRangeValue_Type(Unsigned32):
    """Custom type catmPVclSegAISRDIHigherRangeValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegAISRDIHigherRangeValue_Type.__name__ = "Unsigned32"
_CatmPVclSegAISRDIHigherRangeValue_Object = MibTableColumn
catmPVclSegAISRDIHigherRangeValue = _CatmPVclSegAISRDIHigherRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 15, 1, 2),
    _CatmPVclSegAISRDIHigherRangeValue_Type()
)
catmPVclSegAISRDIHigherRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIHigherRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIHigherRangeValue.setDescription("The last PVCL in a range of PVCLs for which the atmOperStatus to have changed in the last corresponding notification due to Segment AISRDI OAM failure.")
_CatmPVclSegAISRDIRangeStatChStart_Type = TimeStamp
_CatmPVclSegAISRDIRangeStatChStart_Object = MibTableColumn
catmPVclSegAISRDIRangeStatChStart = _CatmPVclSegAISRDIRangeStatChStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 15, 1, 3),
    _CatmPVclSegAISRDIRangeStatChStart_Type()
)
catmPVclSegAISRDIRangeStatChStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRangeStatChStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRangeStatChStart.setDescription("The time stamp at which the first PVCL in the range changed state in the last corresponding notification due to Segment AISRDI OAM failure.")
_CatmPVclSegAISRDIRangeStatChEnd_Type = TimeStamp
_CatmPVclSegAISRDIRangeStatChEnd_Object = MibTableColumn
catmPVclSegAISRDIRangeStatChEnd = _CatmPVclSegAISRDIRangeStatChEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 15, 1, 4),
    _CatmPVclSegAISRDIRangeStatChEnd_Type()
)
catmPVclSegAISRDIRangeStatChEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRangeStatChEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRangeStatChEnd.setDescription("The time stamp at which the last PVCL in the range changed state in the last corresponding notification due to Segment AISRDI OAM failure.")
_CatmEndAISRDIStatChPVclRngeTable_Object = MibTable
catmEndAISRDIStatChPVclRngeTable = _CatmEndAISRDIStatChPVclRngeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 16)
)
if mibBuilder.loadTexts:
    catmEndAISRDIStatChPVclRngeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmEndAISRDIStatChPVclRngeTable.setDescription("This table lists the range of configured PVCs for which end AIS/RDI failure is detected and which are in the end AIS/RDI failed state. It also gives the information about the timestamp at which the the first and last end AIS/RDI failure is detected for the range of PVCs.")
_CatmEndAISRDIStatChPVclRngeEntry_Object = MibTableRow
catmEndAISRDIStatChPVclRngeEntry = _CatmEndAISRDIStatChPVclRngeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 16, 1)
)
catmEndAISRDIStatChPVclRngeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmEndAISRDIStatChPVclRngeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmEndAISRDIStatChPVclRngeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of PVC and End AIS/RDI OAM status to have detected as failed and is presently in the end AIS/RDI failed state.")


class _CatmPVclEndAISRDILowerRangeValue_Type(Unsigned32):
    """Custom type catmPVclEndAISRDILowerRangeValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndAISRDILowerRangeValue_Type.__name__ = "Unsigned32"
_CatmPVclEndAISRDILowerRangeValue_Object = MibTableColumn
catmPVclEndAISRDILowerRangeValue = _CatmPVclEndAISRDILowerRangeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 16, 1, 1),
    _CatmPVclEndAISRDILowerRangeValue_Type()
)
catmPVclEndAISRDILowerRangeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDILowerRangeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDILowerRangeValue.setDescription("The first PVCL in a range of PVCLs for which the atmVclOperStatus to have changed in the last corresponding notification due to End AISRDI OAM failure.")


class _CatmPVclEndAISRDIHigherRngeValue_Type(Unsigned32):
    """Custom type catmPVclEndAISRDIHigherRngeValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndAISRDIHigherRngeValue_Type.__name__ = "Unsigned32"
_CatmPVclEndAISRDIHigherRngeValue_Object = MibTableColumn
catmPVclEndAISRDIHigherRngeValue = _CatmPVclEndAISRDIHigherRngeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 16, 1, 2),
    _CatmPVclEndAISRDIHigherRngeValue_Type()
)
catmPVclEndAISRDIHigherRngeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIHigherRngeValue.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIHigherRngeValue.setDescription("The last PVCL in a range of PVCLs for which the atmOperStatus to have changed in the last corresponding notification due to End AISRDI OAM failure.")
_CatmPVclEndAISRDIRngeStatChStart_Type = TimeStamp
_CatmPVclEndAISRDIRngeStatChStart_Object = MibTableColumn
catmPVclEndAISRDIRngeStatChStart = _CatmPVclEndAISRDIRngeStatChStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 16, 1, 3),
    _CatmPVclEndAISRDIRngeStatChStart_Type()
)
catmPVclEndAISRDIRngeStatChStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRngeStatChStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRngeStatChStart.setDescription("The time stamp at which the first PVCL in the range changed state in the last corresponding notification due to End AISRDI OAM failure.")
_CatmPVclEndAISRDIRangeStatChEnd_Type = TimeStamp
_CatmPVclEndAISRDIRangeStatChEnd_Object = MibTableColumn
catmPVclEndAISRDIRangeStatChEnd = _CatmPVclEndAISRDIRangeStatChEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 16, 1, 4),
    _CatmPVclEndAISRDIRangeStatChEnd_Type()
)
catmPVclEndAISRDIRangeStatChEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRangeStatChEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRangeStatChEnd.setDescription("The time stamp at which the last PVCL in the range changed state in the last corresponding notification due to End AISRDI OAM failure.")
_CatmSegAISRDIStatUpPVclRngeTable_Object = MibTable
catmSegAISRDIStatUpPVclRngeTable = _CatmSegAISRDIStatUpPVclRngeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 17)
)
if mibBuilder.loadTexts:
    catmSegAISRDIStatUpPVclRngeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmSegAISRDIStatUpPVclRngeTable.setDescription("This table lists the range of configured PVCs for which segment AIS/RDI recovery is detected and which are in the segment AIS/RDI recovered state. It also gives the information about the timestamp at which the the first and last segment AIS/RDI recovery is detected for the range of PVCs.")
_CatmSegAISRDIStatUpPVclRngeEntry_Object = MibTableRow
catmSegAISRDIStatUpPVclRngeEntry = _CatmSegAISRDIStatUpPVclRngeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 17, 1)
)
catmSegAISRDIStatUpPVclRngeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmSegAISRDIStatUpPVclRngeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmSegAISRDIStatUpPVclRngeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of PVC and segment AIS/RDI OAM status to have detected as recovered and is presently in the segment AIS/RDI recovered state.")


class _CatmPVclSegAISRDIUpLowerRangeVal_Type(Unsigned32):
    """Custom type catmPVclSegAISRDIUpLowerRangeVal based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegAISRDIUpLowerRangeVal_Type.__name__ = "Unsigned32"
_CatmPVclSegAISRDIUpLowerRangeVal_Object = MibTableColumn
catmPVclSegAISRDIUpLowerRangeVal = _CatmPVclSegAISRDIUpLowerRangeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 17, 1, 1),
    _CatmPVclSegAISRDIUpLowerRangeVal_Type()
)
catmPVclSegAISRDIUpLowerRangeVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIUpLowerRangeVal.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIUpLowerRangeVal.setDescription("The first PVCL in a range of PVCLs for which the Segment AISRDI OAM recovery has been detected in the last corresponding notification .")


class _CatmPVclSegAISRDIUpHigherRngeVal_Type(Unsigned32):
    """Custom type catmPVclSegAISRDIUpHigherRngeVal based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclSegAISRDIUpHigherRngeVal_Type.__name__ = "Unsigned32"
_CatmPVclSegAISRDIUpHigherRngeVal_Object = MibTableColumn
catmPVclSegAISRDIUpHigherRngeVal = _CatmPVclSegAISRDIUpHigherRngeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 17, 1, 2),
    _CatmPVclSegAISRDIUpHigherRngeVal_Type()
)
catmPVclSegAISRDIUpHigherRngeVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIUpHigherRngeVal.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIUpHigherRngeVal.setDescription("The last PVCL in a range of PVCLs for which the Segment AISRDI OAM recovery has been detected in the last corresponding notification .")
_CatmPVclSegAISRDIRngeStatUpStart_Type = TimeStamp
_CatmPVclSegAISRDIRngeStatUpStart_Object = MibTableColumn
catmPVclSegAISRDIRngeStatUpStart = _CatmPVclSegAISRDIRngeStatUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 17, 1, 3),
    _CatmPVclSegAISRDIRngeStatUpStart_Type()
)
catmPVclSegAISRDIRngeStatUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRngeStatUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRngeStatUpStart.setDescription("The time stamp at which the first Segment AISRDI OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmPVclSegAISRDIRangeStatUpEnd_Type = TimeStamp
_CatmPVclSegAISRDIRangeStatUpEnd_Object = MibTableColumn
catmPVclSegAISRDIRangeStatUpEnd = _CatmPVclSegAISRDIRangeStatUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 17, 1, 4),
    _CatmPVclSegAISRDIRangeStatUpEnd_Type()
)
catmPVclSegAISRDIRangeStatUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRangeStatUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclSegAISRDIRangeStatUpEnd.setDescription("The time stamp at which the last Segment AISRDI OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmEndAISRDIStatUpPVclRngeTable_Object = MibTable
catmEndAISRDIStatUpPVclRngeTable = _CatmEndAISRDIStatUpPVclRngeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 18)
)
if mibBuilder.loadTexts:
    catmEndAISRDIStatUpPVclRngeTable.setStatus("current")
if mibBuilder.loadTexts:
    catmEndAISRDIStatUpPVclRngeTable.setDescription("This table lists the range of configured PVCs for which end AIS/RDI recovery is detected and which are in the end AIS/RDI recovered state. It also gives the information about the timestamp at which the the first and last end AIS/RDI recovery is detected for the range of PVCs.")
_CatmEndAISRDIStatUpPVclRngeEntry_Object = MibTableRow
catmEndAISRDIStatUpPVclRngeEntry = _CatmEndAISRDIStatUpPVclRngeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 18, 1)
)
catmEndAISRDIStatUpPVclRngeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "CISCO-ATM-PVCTRAP-EXTN-MIB", "catmStatusChangePVclRangeIndex"),
)
if mibBuilder.loadTexts:
    catmEndAISRDIStatUpPVclRngeEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmEndAISRDIStatUpPVclRngeEntry.setDescription("Each entry in this table represents a range of VCLs and for each VCL there is an active row in the atmVclTable having an atmVclConnKind value of PVC and End AIS/RDI OAM status to have detected as recovered and is presently in the end AIS/RDI recovered state.")


class _CatmPVclEndAISRDIUpLowerRangeVal_Type(Unsigned32):
    """Custom type catmPVclEndAISRDIUpLowerRangeVal based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndAISRDIUpLowerRangeVal_Type.__name__ = "Unsigned32"
_CatmPVclEndAISRDIUpLowerRangeVal_Object = MibTableColumn
catmPVclEndAISRDIUpLowerRangeVal = _CatmPVclEndAISRDIUpLowerRangeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 18, 1, 1),
    _CatmPVclEndAISRDIUpLowerRangeVal_Type()
)
catmPVclEndAISRDIUpLowerRangeVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIUpLowerRangeVal.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIUpLowerRangeVal.setDescription("The first PVCL in a range of PVCLs for which the End AISRDI OAM recovery has been detected in the last corresponding notification .")


class _CatmPVclEndAISRDIUpHigherRngeVal_Type(Unsigned32):
    """Custom type catmPVclEndAISRDIUpHigherRngeVal based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CatmPVclEndAISRDIUpHigherRngeVal_Type.__name__ = "Unsigned32"
_CatmPVclEndAISRDIUpHigherRngeVal_Object = MibTableColumn
catmPVclEndAISRDIUpHigherRngeVal = _CatmPVclEndAISRDIUpHigherRngeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 18, 1, 2),
    _CatmPVclEndAISRDIUpHigherRngeVal_Type()
)
catmPVclEndAISRDIUpHigherRngeVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIUpHigherRngeVal.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIUpHigherRngeVal.setDescription("The last PVCL in a range of PVCLs for which the End AISRDI OAM recovery has been detected in the last corresponding notification .")
_CatmPVclEndAISRDIRngeStatUpStart_Type = TimeStamp
_CatmPVclEndAISRDIRngeStatUpStart_Object = MibTableColumn
catmPVclEndAISRDIRngeStatUpStart = _CatmPVclEndAISRDIRngeStatUpStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 18, 1, 3),
    _CatmPVclEndAISRDIRngeStatUpStart_Type()
)
catmPVclEndAISRDIRngeStatUpStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRngeStatUpStart.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRngeStatUpStart.setDescription("The time stamp at which the first End AISRDI OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CatmPVclEndAISRDIRangeStatUpEnd_Type = TimeStamp
_CatmPVclEndAISRDIRangeStatUpEnd_Object = MibTableColumn
catmPVclEndAISRDIRangeStatUpEnd = _CatmPVclEndAISRDIRangeStatUpEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 1, 18, 1, 4),
    _CatmPVclEndAISRDIRangeStatUpEnd_Type()
)
catmPVclEndAISRDIRangeStatUpEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRangeStatUpEnd.setStatus("current")
if mibBuilder.loadTexts:
    catmPVclEndAISRDIRangeStatUpEnd.setDescription("The time stamp at which the last End AISRDI OAM recovery is detected on any of the PVCLs in the range in the last corresponding notification .")
_CAtmPvcTrapExtnMIBNotifPrefix_ObjectIdentity = ObjectIdentity
cAtmPvcTrapExtnMIBNotifPrefix = _CAtmPvcTrapExtnMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2)
)
_CAtmPvcTrapExtnMIBNotif_ObjectIdentity = ObjectIdentity
cAtmPvcTrapExtnMIBNotif = _CAtmPvcTrapExtnMIBNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0)
)
_CiscoAtmPvcTrapExtnMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmPvcTrapExtnMIBConformance = _CiscoAtmPvcTrapExtnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3)
)
_CiscoAtmPvcTrapExtnMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmPvcTrapExtnMIBCompliances = _CiscoAtmPvcTrapExtnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 1)
)
_CiscoAtmPvcTrapExtnMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmPvcTrapExtnMIBGroups = _CiscoAtmPvcTrapExtnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 2)
)
atmInterfaceConfEntry.registerAugmentions(
    ("CISCO-ATM-PVCTRAP-EXTN-MIB",
     "catmInterfaceExt2Entry")
)
catmInterfaceExt2Entry.setIndexNames(*atmInterfaceConfEntry.getIndexNames())

# Managed Objects groups

ciscoAtmPvcTrapExtnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 2, 1)
)
ciscoAtmPvcTrapExtnGroup.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegCCOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegCCOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndCCOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndCCOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAISRDIOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAISRDIOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAnyOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAnyOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfTypeOfOAMFailure"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentlyDownToUpPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDILowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegCCOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegCCOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndCCOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndCCOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAISRDIOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAISRDIOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAnyOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAnyOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfTypeOfOAMRecover"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclCurFailTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclPrevRecoverTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclFailureReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevUpPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevUpPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeFailureReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclCurRecoverTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclPrevFailTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRecoveryReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevDownPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevDownPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeRecoveryReason"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnGroup.setDescription("A collection of objects providing parameters for extended pvc traps.")

ciscoAtmPvcTrapExtnGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 2, 5)
)
ciscoAtmPvcTrapExtnGroup1.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegCCOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegCCOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndCCOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndCCOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAISRDIOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAISRDIOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAnyOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAnyOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfTypeOfOAMFailure"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentlyDownToUpPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDILowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegCCOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegCCOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndCCOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndCCOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAISRDIOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAISRDIOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAnyOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAnyOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfTypeOfOAMRecover"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclCurFailTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclPrevRecoverTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclFailureReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmDownPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevUpPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevUpPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeFailureReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusUpTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclCurRecoverTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclPrevFailTime"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRecoveryReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegCCRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndCCRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIUpLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIUpHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclAISRDIRangeStatusUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclLowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmUpPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevDownPVclRangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPrevDownPVclRangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclRangeRecoveryReason"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegAISRDIFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegAISRDIFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndAISRDIFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndAISRDIFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegAISRDIRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegAISRDIRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndAISRDIRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndAISRDIRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIStatTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIStatChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIStatChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIStatTransition"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIStatChangeStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIStatChangeEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDILowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIHigherRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIRangeStatChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIRangeStatChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDILowerRangeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIHigherRngeValue"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIRngeStatChStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIRangeStatChEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIStatUpTransit"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIStatUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIStatUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIStatUpTransit"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIStatUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIStatUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIUpLowerRangeVal"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIUpHigherRngeVal"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIRngeStatUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclSegAISRDIRangeStatUpEnd"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIUpLowerRangeVal"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIUpHigherRngeVal"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIRngeStatUpStart"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmPVclEndAISRDIRangeStatUpEnd"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnGroup1.setDescription("A collection of objects providing parameters for extended pvc traps.")


# Notification objects

catmIntfPvcUpTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 1)
)
catmIntfPvcUpTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentlyDownToUpPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcUpTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    catmIntfPvcUpTrap.setDescription("A notification indicating that one or more PVCLs on this interface has changed state back to 'up' since the last catmIntfPvcUpTrap was sent.")

catmIntfPvcOAMFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 2)
)
catmIntfPvcOAMFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentOAMFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcOAMFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcOAMFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has OAM loop back failed since the last catmIntfPvcOAMFailuresTrap was sent.")

catmIntfPvcSegCCOAMFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 3)
)
catmIntfPvcSegCCOAMFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegCCOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegCCOAMFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcSegCCOAMFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcSegCCOAMFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has Segment CC OAM failure since the last catmIntfPvcSegCCOAMFailureTrap was sent.")

catmIntfPvcEndCCOAMFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 4)
)
catmIntfPvcEndCCOAMFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndCCOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndCCOAMFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcEndCCOAMFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcEndCCOAMFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has End-to-End CC OAM failure since the last catmIntfPvcEndCCOAMFailureTrap was sent.")

catmIntfPvcAISRDIOAMFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 5)
)
catmIntfPvcAISRDIOAMFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAISRDIOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAISRDIOAMFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcAISRDIOAMFailureTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    catmIntfPvcAISRDIOAMFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has AIS RDI OAM failure since the last catmIntfPvcAISRDIOAMFailureTrap was sent.")

catmIntfPvcAnyOAMFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 6)
)
catmIntfPvcAnyOAMFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAnyOAMFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAnyOAMFailingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfTypeOfOAMFailure"))
)
if mibBuilder.loadTexts:
    catmIntfPvcAnyOAMFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcAnyOAMFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has one or more OAM failed since the last catmIntfPvcAnyOAMFailureTrap was sent.")

catmIntfPvcOAMRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 7)
)
catmIntfPvcOAMRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentOAMRcovingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcOAMRecoverTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcOAMRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has OAM loop back recovered since the last catmIntfPvcOAMRecoversTrap was sent.")

catmIntfPvcSegCCOAMRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 8)
)
catmIntfPvcSegCCOAMRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegCCOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegCCOAMRcovingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcSegCCOAMRecoverTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcSegCCOAMRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has Segment CC OAM recovery since the last catmIntfPvcSegCCOAMRecoverTrap was sent.")

catmIntfPvcEndCCOAMRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 9)
)
catmIntfPvcEndCCOAMRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndCCOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndCCOAMRcovingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcEndCCOAMRecoverTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcEndCCOAMRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has End-to-End CC OAM recovery since the last catmIntfPvcEndCCOAMRecoverTrap was sent.")

catmIntfPvcAISRDIOAMRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 10)
)
catmIntfPvcAISRDIOAMRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAISRDIOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAISRDIOAMRcovingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcAISRDIOAMRecoverTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    catmIntfPvcAISRDIOAMRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has AIS RDI OAM recovery since the last catmIntfPvcAISRDIOAMRecoverTrap was sent.")

catmIntfPvcAnyOAMRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 11)
)
catmIntfPvcAnyOAMRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfAnyOAMRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurAnyOAMRcovingPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfTypeOfOAMRecover"))
)
if mibBuilder.loadTexts:
    catmIntfPvcAnyOAMRecoverTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcAnyOAMRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has one or more OAM recovered since the last catmIntfPvcAnyOAMRecoverTrap was sent.")

catmIntfPvcUp2Trap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 12)
)
catmIntfPvcUp2Trap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurrentlyDownToUpPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcUp2Trap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcUp2Trap.setDescription("A notification indicating that one or more PVCLs on this interface has changed state back to 'up' since the last catmIntfPvcUp2Trap was sent.")

catmIntfPvcDownTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 13)
)
catmIntfPvcDownTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfPvcFailures"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfCurrentlyFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcDownTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcDownTrap.setDescription("A notification indicating that one or more PVCLs on this interface has changed state back to 'down' since the last catmIntfPvcDownTrap was sent.")

catmIntfPvcSegAISRDIFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 14)
)
catmIntfPvcSegAISRDIFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegAISRDIFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegAISRDIFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcSegAISRDIFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcSegAISRDIFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has segment AIS/RDI OAM failure since the last catmIntfPvcSegAISRDIFailureTrap was sent.")

catmIntfPvcEndAISRDIFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 15)
)
catmIntfPvcEndAISRDIFailureTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndAISRDIFailedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndAISRDIFailingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcEndAISRDIFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcEndAISRDIFailureTrap.setDescription("A notification indicating that one or more PVCLs on this interface has end AIS/RDI OAM failure since the last catmIntfPvcEndAISRDIFailureTrap was sent.")

catmIntfPvcSegAISRDIRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 16)
)
catmIntfPvcSegAISRDIRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfSegAISRDIRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurSegAISRDIRcovingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcSegAISRDIRecoverTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcSegAISRDIRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has segment AIS/RDI OAM recovery since the last catmIntfPvcSegAISRDIRecoverTrap was sent.")

catmIntfPvcEndAISRDIRecoverTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 2, 0, 17)
)
catmIntfPvcEndAISRDIRecoverTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfEndAISRDIRcovedPVcls"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfCurEndAISRDIRcovingPVcls"))
)
if mibBuilder.loadTexts:
    catmIntfPvcEndAISRDIRecoverTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    catmIntfPvcEndAISRDIRecoverTrap.setDescription("A notification indicating that one or more PVCLs on this interface has end AIS/RDI OAM recovery since the last catmIntfPvcEndAISRDIRecoverTrap was sent.")


# Notifications groups

ciscoAtmPvcTrapExtnNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 2, 2)
)
ciscoAtmPvcTrapExtnNotifGroup.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcUpTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegCCOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndCCOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAISRDIOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAnyOAMFailureTrap"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnNotifGroup.setDescription("A collection of objects used as notifications for extended pvc traps.")

ciscoAtmPvcTrapExtnNotifGroup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 2, 3)
)
ciscoAtmPvcTrapExtnNotifGroup1.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegCCOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndCCOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAISRDIOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAnyOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegCCOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndCCOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAISRDIOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAnyOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcUp2Trap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcDownTrap"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnNotifGroup1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnNotifGroup1.setDescription("A collection of objects used as notifications for extended pvc traps.")

ciscoAtmPvcTrapExtnNotifGroup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 2, 4)
)
ciscoAtmPvcTrapExtnNotifGroup2.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegCCOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndCCOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAnyOAMFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegCCOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndCCOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcAnyOAMRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcUp2Trap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcDownTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegAISRDIFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndAISRDIFailureTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcSegAISRDIRecoverTrap"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "catmIntfPvcEndAISRDIRecoverTrap"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnNotifGroup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnNotifGroup2.setDescription("A collection of objects used as notifications for extended pvc traps.")


# Agent capabilities


# Module compliance

ciscoAtmPvcTrapExtnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 1, 1)
)
ciscoAtmPvcTrapExtnMIBCompliance.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "ciscoAtmPvcTrapExtnGroup"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "ciscoAtmPvcTrapExtnNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIBCompliance.setDescription("The compliance statement for entities which implement this extended pvc traps.")

ciscoAtmPvcTrapExtnMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 1, 2)
)
ciscoAtmPvcTrapExtnMIBCompliance1.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "ciscoAtmPvcTrapExtnGroup"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "ciscoAtmPvcTrapExtnNotifGroup1"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIBCompliance1.setDescription("The compliance statement for entities which implement this extended pvc traps.")

ciscoAtmPvcTrapExtnMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 97, 3, 1, 3)
)
ciscoAtmPvcTrapExtnMIBCompliance2.setObjects(
      *(("CISCO-ATM-PVCTRAP-EXTN-MIB", "ciscoAtmPvcTrapExtnGroup1"),
        ("CISCO-ATM-PVCTRAP-EXTN-MIB", "ciscoAtmPvcTrapExtnNotifGroup2"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcTrapExtnMIBCompliance2.setDescription("The compliance statement for entities which implement this extended pvc traps.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-PVCTRAP-EXTN-MIB",
    **{"CatmOAMRecoveryType": CatmOAMRecoveryType,
       "CatmOAMFailureType": CatmOAMFailureType,
       "ciscoAtmPvcTrapExtnMIB": ciscoAtmPvcTrapExtnMIB,
       "ciscoAtmPvcTrapExtnMIBObjects": ciscoAtmPvcTrapExtnMIBObjects,
       "catmInterfaceExt2Table": catmInterfaceExt2Table,
       "catmInterfaceExt2Entry": catmInterfaceExt2Entry,
       "catmIntfCurrentlyDownToUpPVcls": catmIntfCurrentlyDownToUpPVcls,
       "catmIntfOAMFailedPVcls": catmIntfOAMFailedPVcls,
       "catmIntfCurrentOAMFailingPVcls": catmIntfCurrentOAMFailingPVcls,
       "catmIntfSegCCOAMFailedPVcls": catmIntfSegCCOAMFailedPVcls,
       "catmIntfCurSegCCOAMFailingPVcls": catmIntfCurSegCCOAMFailingPVcls,
       "catmIntfEndCCOAMFailedPVcls": catmIntfEndCCOAMFailedPVcls,
       "catmIntfCurEndCCOAMFailingPVcls": catmIntfCurEndCCOAMFailingPVcls,
       "catmIntfAISRDIOAMFailedPVcls": catmIntfAISRDIOAMFailedPVcls,
       "catmIntfCurAISRDIOAMFailingPVcls": catmIntfCurAISRDIOAMFailingPVcls,
       "catmIntfAnyOAMFailedPVcls": catmIntfAnyOAMFailedPVcls,
       "catmIntfCurAnyOAMFailingPVcls": catmIntfCurAnyOAMFailingPVcls,
       "catmIntfTypeOfOAMFailure": catmIntfTypeOfOAMFailure,
       "catmIntfOAMRcovedPVcls": catmIntfOAMRcovedPVcls,
       "catmIntfCurrentOAMRcovingPVcls": catmIntfCurrentOAMRcovingPVcls,
       "catmIntfSegCCOAMRcovedPVcls": catmIntfSegCCOAMRcovedPVcls,
       "catmIntfCurSegCCOAMRcovingPVcls": catmIntfCurSegCCOAMRcovingPVcls,
       "catmIntfEndCCOAMRcovedPVcls": catmIntfEndCCOAMRcovedPVcls,
       "catmIntfCurEndCCOAMRcovingPVcls": catmIntfCurEndCCOAMRcovingPVcls,
       "catmIntfAISRDIOAMRcovedPVcls": catmIntfAISRDIOAMRcovedPVcls,
       "catmIntfCurAISRDIOAMRcovingPVcls": catmIntfCurAISRDIOAMRcovingPVcls,
       "catmIntfAnyOAMRcovedPVcls": catmIntfAnyOAMRcovedPVcls,
       "catmIntfCurAnyOAMRcovingPVcls": catmIntfCurAnyOAMRcovingPVcls,
       "catmIntfTypeOfOAMRecover": catmIntfTypeOfOAMRecover,
       "catmIntfSegAISRDIFailedPVcls": catmIntfSegAISRDIFailedPVcls,
       "catmIntfCurSegAISRDIFailingPVcls": catmIntfCurSegAISRDIFailingPVcls,
       "catmIntfEndAISRDIFailedPVcls": catmIntfEndAISRDIFailedPVcls,
       "catmIntfCurEndAISRDIFailingPVcls": catmIntfCurEndAISRDIFailingPVcls,
       "catmIntfSegAISRDIRcovedPVcls": catmIntfSegAISRDIRcovedPVcls,
       "catmIntfCurSegAISRDIRcovingPVcls": catmIntfCurSegAISRDIRcovingPVcls,
       "catmIntfEndAISRDIRcovedPVcls": catmIntfEndAISRDIRcovedPVcls,
       "catmIntfCurEndAISRDIRcovingPVcls": catmIntfCurEndAISRDIRcovingPVcls,
       "catmCurStatChangePVclTable": catmCurStatChangePVclTable,
       "catmCurStatChangePVclEntry": catmCurStatChangePVclEntry,
       "catmPVclStatusTransition": catmPVclStatusTransition,
       "catmPVclStatusChangeStart": catmPVclStatusChangeStart,
       "catmPVclStatusChangeEnd": catmPVclStatusChangeEnd,
       "catmPVclSegCCStatusTransition": catmPVclSegCCStatusTransition,
       "catmPVclSegCCStatusChangeStart": catmPVclSegCCStatusChangeStart,
       "catmPVclSegCCStatusChangeEnd": catmPVclSegCCStatusChangeEnd,
       "catmPVclEndCCStatusTransition": catmPVclEndCCStatusTransition,
       "catmPVclEndCCStatusChangeStart": catmPVclEndCCStatusChangeStart,
       "catmPVclEndCCStatusChangeEnd": catmPVclEndCCStatusChangeEnd,
       "catmPVclAISRDIStatusTransition": catmPVclAISRDIStatusTransition,
       "catmPVclAISRDIStatusChangeStart": catmPVclAISRDIStatusChangeStart,
       "catmPVclAISRDIStatusChangeEnd": catmPVclAISRDIStatusChangeEnd,
       "catmPVclCurFailTime": catmPVclCurFailTime,
       "catmPVclPrevRecoverTime": catmPVclPrevRecoverTime,
       "catmPVclFailureReason": catmPVclFailureReason,
       "catmPVclSegAISRDIStatTransition": catmPVclSegAISRDIStatTransition,
       "catmPVclSegAISRDIStatChangeStart": catmPVclSegAISRDIStatChangeStart,
       "catmPVclSegAISRDIStatChangeEnd": catmPVclSegAISRDIStatChangeEnd,
       "catmPVclEndAISRDIStatTransition": catmPVclEndAISRDIStatTransition,
       "catmPVclEndAISRDIStatChangeStart": catmPVclEndAISRDIStatChangeStart,
       "catmPVclEndAISRDIStatChangeEnd": catmPVclEndAISRDIStatChangeEnd,
       "catmStatusChangePVclRangeTable": catmStatusChangePVclRangeTable,
       "catmStatusChangePVclRangeEntry": catmStatusChangePVclRangeEntry,
       "catmStatusChangePVclRangeIndex": catmStatusChangePVclRangeIndex,
       "catmPVclLowerRangeValue": catmPVclLowerRangeValue,
       "catmPVclHigherRangeValue": catmPVclHigherRangeValue,
       "catmPVclRangeStatusChangeStart": catmPVclRangeStatusChangeStart,
       "catmPVclRangeStatusChangeEnd": catmPVclRangeStatusChangeEnd,
       "catmSegCCStatusChPVclRangeTable": catmSegCCStatusChPVclRangeTable,
       "catmSegCCStatusChPVclRangeEntry": catmSegCCStatusChPVclRangeEntry,
       "catmPVclSegCCLowerRangeValue": catmPVclSegCCLowerRangeValue,
       "catmPVclSegCCHigherRangeValue": catmPVclSegCCHigherRangeValue,
       "catmPVclSegCCRangeStatusChStart": catmPVclSegCCRangeStatusChStart,
       "catmPVclSegCCRangeStatusChEnd": catmPVclSegCCRangeStatusChEnd,
       "catmEndCCStatusChPVclRangeTable": catmEndCCStatusChPVclRangeTable,
       "catmEndCCStatusChPVclRangeEntry": catmEndCCStatusChPVclRangeEntry,
       "catmPVclEndCCLowerRangeValue": catmPVclEndCCLowerRangeValue,
       "catmPVclEndCCHigherRangeValue": catmPVclEndCCHigherRangeValue,
       "catmPVclEndCCRangeStatusChStart": catmPVclEndCCRangeStatusChStart,
       "catmPVclEndCCRangeStatusChEnd": catmPVclEndCCRangeStatusChEnd,
       "catmAISRDIStatusChPVclRangeTable": catmAISRDIStatusChPVclRangeTable,
       "catmAISRDIStatusChPVclRangeEntry": catmAISRDIStatusChPVclRangeEntry,
       "catmPVclAISRDILowerRangeValue": catmPVclAISRDILowerRangeValue,
       "catmPVclAISRDIHigherRangeValue": catmPVclAISRDIHigherRangeValue,
       "catmPVclAISRDIRangeStatusChStart": catmPVclAISRDIRangeStatusChStart,
       "catmPVclAISRDIRangeStatusChEnd": catmPVclAISRDIRangeStatusChEnd,
       "catmDownPVclRangeTable": catmDownPVclRangeTable,
       "catmDownPVclRangeEntry": catmDownPVclRangeEntry,
       "catmDownPVclLowerRangeValue": catmDownPVclLowerRangeValue,
       "catmDownPVclHigherRangeValue": catmDownPVclHigherRangeValue,
       "catmDownPVclRangeStart": catmDownPVclRangeStart,
       "catmDownPVclRangeEnd": catmDownPVclRangeEnd,
       "catmPrevUpPVclRangeStart": catmPrevUpPVclRangeStart,
       "catmPrevUpPVclRangeEnd": catmPrevUpPVclRangeEnd,
       "catmPVclRangeFailureReason": catmPVclRangeFailureReason,
       "catmCurStatusUpPVclTable": catmCurStatusUpPVclTable,
       "catmCurStatusUpPVclEntry": catmCurStatusUpPVclEntry,
       "catmPVclStatusUpTransition": catmPVclStatusUpTransition,
       "catmPVclStatusUpStart": catmPVclStatusUpStart,
       "catmPVclStatusUpEnd": catmPVclStatusUpEnd,
       "catmPVclSegCCStatusUpTransition": catmPVclSegCCStatusUpTransition,
       "catmPVclSegCCStatusUpStart": catmPVclSegCCStatusUpStart,
       "catmPVclSegCCStatusUpEnd": catmPVclSegCCStatusUpEnd,
       "catmPVclEndCCStatusUpTransition": catmPVclEndCCStatusUpTransition,
       "catmPVclEndCCStatusUpStart": catmPVclEndCCStatusUpStart,
       "catmPVclEndCCStatusUpEnd": catmPVclEndCCStatusUpEnd,
       "catmPVclAISRDIStatusUpTransition": catmPVclAISRDIStatusUpTransition,
       "catmPVclAISRDIStatusUpStart": catmPVclAISRDIStatusUpStart,
       "catmPVclAISRDIStatusUpEnd": catmPVclAISRDIStatusUpEnd,
       "catmPVclCurRecoverTime": catmPVclCurRecoverTime,
       "catmPVclPrevFailTime": catmPVclPrevFailTime,
       "catmPVclRecoveryReason": catmPVclRecoveryReason,
       "catmPVclSegAISRDIStatUpTransit": catmPVclSegAISRDIStatUpTransit,
       "catmPVclSegAISRDIStatUpStart": catmPVclSegAISRDIStatUpStart,
       "catmPVclSegAISRDIStatUpEnd": catmPVclSegAISRDIStatUpEnd,
       "catmPVclEndAISRDIStatUpTransit": catmPVclEndAISRDIStatUpTransit,
       "catmPVclEndAISRDIStatUpStart": catmPVclEndAISRDIStatUpStart,
       "catmPVclEndAISRDIStatUpEnd": catmPVclEndAISRDIStatUpEnd,
       "catmStatusUpPVclRangeTable": catmStatusUpPVclRangeTable,
       "catmStatusUpPVclRangeEntry": catmStatusUpPVclRangeEntry,
       "catmPVclUpLowerRangeValue": catmPVclUpLowerRangeValue,
       "catmPVclUpHigherRangeValue": catmPVclUpHigherRangeValue,
       "catmPVclRangeStatusUpStart": catmPVclRangeStatusUpStart,
       "catmPVclRangeStatusUpEnd": catmPVclRangeStatusUpEnd,
       "catmSegCCStatusUpPVclRangeTable": catmSegCCStatusUpPVclRangeTable,
       "catmSegCCStatusUpPVclRangeEntry": catmSegCCStatusUpPVclRangeEntry,
       "catmPVclSegCCUpLowerRangeValue": catmPVclSegCCUpLowerRangeValue,
       "catmPVclSegCCUpHigherRangeValue": catmPVclSegCCUpHigherRangeValue,
       "catmPVclSegCCRangeStatusUpStart": catmPVclSegCCRangeStatusUpStart,
       "catmPVclSegCCRangeStatusUpEnd": catmPVclSegCCRangeStatusUpEnd,
       "catmEndCCStatusUpPVclRangeTable": catmEndCCStatusUpPVclRangeTable,
       "catmEndCCStatusUpPVclRangeEntry": catmEndCCStatusUpPVclRangeEntry,
       "catmPVclEndCCUpLowerRangeValue": catmPVclEndCCUpLowerRangeValue,
       "catmPVclEndCCUpHigherRangeValue": catmPVclEndCCUpHigherRangeValue,
       "catmPVclEndCCRangeStatusUpStart": catmPVclEndCCRangeStatusUpStart,
       "catmPVclEndCCRangeStatusUpEnd": catmPVclEndCCRangeStatusUpEnd,
       "catmAISRDIStatusUpPVclRangeTable": catmAISRDIStatusUpPVclRangeTable,
       "catmAISRDIStatusUpPVclRangeEntry": catmAISRDIStatusUpPVclRangeEntry,
       "catmPVclAISRDIUpLowerRangeValue": catmPVclAISRDIUpLowerRangeValue,
       "catmPVclAISRDIUpHigherRangeValue": catmPVclAISRDIUpHigherRangeValue,
       "catmPVclAISRDIRangeStatusUpStart": catmPVclAISRDIRangeStatusUpStart,
       "catmPVclAISRDIRangeStatusUpEnd": catmPVclAISRDIRangeStatusUpEnd,
       "catmUpPVclRangeTable": catmUpPVclRangeTable,
       "catmUpPVclRangeEntry": catmUpPVclRangeEntry,
       "catmUpPVclLowerRangeValue": catmUpPVclLowerRangeValue,
       "catmUpPVclHigherRangeValue": catmUpPVclHigherRangeValue,
       "catmUpPVclRangeStart": catmUpPVclRangeStart,
       "catmUpPVclRangeEnd": catmUpPVclRangeEnd,
       "catmPrevDownPVclRangeStart": catmPrevDownPVclRangeStart,
       "catmPrevDownPVclRangeEnd": catmPrevDownPVclRangeEnd,
       "catmPVclRangeRecoveryReason": catmPVclRangeRecoveryReason,
       "catmSegAISRDIStatChPVclRngeTable": catmSegAISRDIStatChPVclRngeTable,
       "catmSegAISRDIStatChPVclRngeEntry": catmSegAISRDIStatChPVclRngeEntry,
       "catmPVclSegAISRDILowerRangeValue": catmPVclSegAISRDILowerRangeValue,
       "catmPVclSegAISRDIHigherRangeValue": catmPVclSegAISRDIHigherRangeValue,
       "catmPVclSegAISRDIRangeStatChStart": catmPVclSegAISRDIRangeStatChStart,
       "catmPVclSegAISRDIRangeStatChEnd": catmPVclSegAISRDIRangeStatChEnd,
       "catmEndAISRDIStatChPVclRngeTable": catmEndAISRDIStatChPVclRngeTable,
       "catmEndAISRDIStatChPVclRngeEntry": catmEndAISRDIStatChPVclRngeEntry,
       "catmPVclEndAISRDILowerRangeValue": catmPVclEndAISRDILowerRangeValue,
       "catmPVclEndAISRDIHigherRngeValue": catmPVclEndAISRDIHigherRngeValue,
       "catmPVclEndAISRDIRngeStatChStart": catmPVclEndAISRDIRngeStatChStart,
       "catmPVclEndAISRDIRangeStatChEnd": catmPVclEndAISRDIRangeStatChEnd,
       "catmSegAISRDIStatUpPVclRngeTable": catmSegAISRDIStatUpPVclRngeTable,
       "catmSegAISRDIStatUpPVclRngeEntry": catmSegAISRDIStatUpPVclRngeEntry,
       "catmPVclSegAISRDIUpLowerRangeVal": catmPVclSegAISRDIUpLowerRangeVal,
       "catmPVclSegAISRDIUpHigherRngeVal": catmPVclSegAISRDIUpHigherRngeVal,
       "catmPVclSegAISRDIRngeStatUpStart": catmPVclSegAISRDIRngeStatUpStart,
       "catmPVclSegAISRDIRangeStatUpEnd": catmPVclSegAISRDIRangeStatUpEnd,
       "catmEndAISRDIStatUpPVclRngeTable": catmEndAISRDIStatUpPVclRngeTable,
       "catmEndAISRDIStatUpPVclRngeEntry": catmEndAISRDIStatUpPVclRngeEntry,
       "catmPVclEndAISRDIUpLowerRangeVal": catmPVclEndAISRDIUpLowerRangeVal,
       "catmPVclEndAISRDIUpHigherRngeVal": catmPVclEndAISRDIUpHigherRngeVal,
       "catmPVclEndAISRDIRngeStatUpStart": catmPVclEndAISRDIRngeStatUpStart,
       "catmPVclEndAISRDIRangeStatUpEnd": catmPVclEndAISRDIRangeStatUpEnd,
       "cAtmPvcTrapExtnMIBNotifPrefix": cAtmPvcTrapExtnMIBNotifPrefix,
       "cAtmPvcTrapExtnMIBNotif": cAtmPvcTrapExtnMIBNotif,
       "catmIntfPvcUpTrap": catmIntfPvcUpTrap,
       "catmIntfPvcOAMFailureTrap": catmIntfPvcOAMFailureTrap,
       "catmIntfPvcSegCCOAMFailureTrap": catmIntfPvcSegCCOAMFailureTrap,
       "catmIntfPvcEndCCOAMFailureTrap": catmIntfPvcEndCCOAMFailureTrap,
       "catmIntfPvcAISRDIOAMFailureTrap": catmIntfPvcAISRDIOAMFailureTrap,
       "catmIntfPvcAnyOAMFailureTrap": catmIntfPvcAnyOAMFailureTrap,
       "catmIntfPvcOAMRecoverTrap": catmIntfPvcOAMRecoverTrap,
       "catmIntfPvcSegCCOAMRecoverTrap": catmIntfPvcSegCCOAMRecoverTrap,
       "catmIntfPvcEndCCOAMRecoverTrap": catmIntfPvcEndCCOAMRecoverTrap,
       "catmIntfPvcAISRDIOAMRecoverTrap": catmIntfPvcAISRDIOAMRecoverTrap,
       "catmIntfPvcAnyOAMRecoverTrap": catmIntfPvcAnyOAMRecoverTrap,
       "catmIntfPvcUp2Trap": catmIntfPvcUp2Trap,
       "catmIntfPvcDownTrap": catmIntfPvcDownTrap,
       "catmIntfPvcSegAISRDIFailureTrap": catmIntfPvcSegAISRDIFailureTrap,
       "catmIntfPvcEndAISRDIFailureTrap": catmIntfPvcEndAISRDIFailureTrap,
       "catmIntfPvcSegAISRDIRecoverTrap": catmIntfPvcSegAISRDIRecoverTrap,
       "catmIntfPvcEndAISRDIRecoverTrap": catmIntfPvcEndAISRDIRecoverTrap,
       "ciscoAtmPvcTrapExtnMIBConformance": ciscoAtmPvcTrapExtnMIBConformance,
       "ciscoAtmPvcTrapExtnMIBCompliances": ciscoAtmPvcTrapExtnMIBCompliances,
       "ciscoAtmPvcTrapExtnMIBCompliance": ciscoAtmPvcTrapExtnMIBCompliance,
       "ciscoAtmPvcTrapExtnMIBCompliance1": ciscoAtmPvcTrapExtnMIBCompliance1,
       "ciscoAtmPvcTrapExtnMIBCompliance2": ciscoAtmPvcTrapExtnMIBCompliance2,
       "ciscoAtmPvcTrapExtnMIBGroups": ciscoAtmPvcTrapExtnMIBGroups,
       "ciscoAtmPvcTrapExtnGroup": ciscoAtmPvcTrapExtnGroup,
       "ciscoAtmPvcTrapExtnNotifGroup": ciscoAtmPvcTrapExtnNotifGroup,
       "ciscoAtmPvcTrapExtnNotifGroup1": ciscoAtmPvcTrapExtnNotifGroup1,
       "ciscoAtmPvcTrapExtnNotifGroup2": ciscoAtmPvcTrapExtnNotifGroup2,
       "ciscoAtmPvcTrapExtnGroup1": ciscoAtmPvcTrapExtnGroup1}
)
