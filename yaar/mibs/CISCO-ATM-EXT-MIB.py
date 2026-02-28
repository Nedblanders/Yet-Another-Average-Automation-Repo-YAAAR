# SNMP MIB module (CISCO-ATM-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:06 2026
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

(aal5VccEntry,
 atmVclEntry) = mibBuilder.importSymbols(
    "ATM-MIB",
    "aal5VccEntry",
    "atmVclEntry")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAtmExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88)
)
if mibBuilder.loadTexts:
    ciscoAtmExtMIB.setRevisions(
        ("2003-01-06 00:00",
         "1997-06-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmExtMIB.setLastUpdated("200301060000Z")
if mibBuilder.loadTexts:
    ciscoAtmExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmExtMIB.setDescription("An extension to the Cisco ATM MIB module for managing ATM implementations. Acronyms and terms used in the MIB module: AAL5 -- ATM adaptation layer 5. AIS -- Alarm Indication Signal. CC -- Continuity Check. End-to-end -- End-to-end continuity checking. Monitoring occurs on the entire VC between two ATM end stations. F5 OAM -- OAM information flow between network elements (NEs) used within virtual connections to report degraded virtual channel performance. OAM -- Operations, Administration and Maintenance. RDI -- Remote Detection Indication. Segment -- Segment continuity checking. Monitoring occurs on a VC segment between a router and a first-hop ATM switch. VC -- Virtual Channel. VCC -- Virtual Channel Connection. VCL -- Virtual Channel Link.")


# Types definitions


# TEXTUAL-CONVENTIONS



class OamCCStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("ready", 1),
          ("waitActiveResponse", 2),
          ("waitActiveConfirm", 3),
          ("active", 4),
          ("waitDeactiveConfirm", 5))
    )

    if mibBuilder.loadTexts:
        description = "OAM Continuity check (CC) status. ready(1) -- CC is not activated on VC. waitActiveResponse(2) -- Waiting for active-response. waitActiveConfirm(3) -- Waiting for active-confirm. active(4) -- CC is activated on VC. waitDeactiveConfirm(5) -- Waiting for deactivate confirm."


class OamCCVcState(TextualConvention, Integer32):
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
        *(("verified", 1),
          ("aisrdi", 2),
          ("notManaged", 3))
    )

    if mibBuilder.loadTexts:
        description = "OAM Continuity check (CC) VC state. verified(1) -- CC is successful. VC is up. aisrdi(2) -- CC failed. VC is down. notManaged(3) -- VC is not managed by CC."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmExtMIBObjects = _CiscoAtmExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1)
)
_CAal5VccExtMIBObjects_ObjectIdentity = ObjectIdentity
cAal5VccExtMIBObjects = _CAal5VccExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1)
)
_CAal5VccExtTable_Object = MibTable
cAal5VccExtTable = _CAal5VccExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cAal5VccExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccExtTable.setDescription("This table contains AAL5 VCC performance parameters beyond that provided by cAal5VccEntry.")
_CAal5VccExtEntry_Object = MibTableRow
cAal5VccExtEntry = _CAal5VccExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cAal5VccExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccExtEntry.setDescription("This list contains the additinal AAL5 VCC performance parameters beyond that provided by cAal5VccEntry.")
_CAal5VccExtCompEnabled_Type = TruthValue
_CAal5VccExtCompEnabled_Object = MibTableColumn
cAal5VccExtCompEnabled = _CAal5VccExtCompEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1, 1, 1, 1),
    _CAal5VccExtCompEnabled_Type()
)
cAal5VccExtCompEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccExtCompEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccExtCompEnabled.setDescription("Boolean, if compression enabled for VCC.")
_CAal5VccExtVoice_Type = TruthValue
_CAal5VccExtVoice_Object = MibTableColumn
cAal5VccExtVoice = _CAal5VccExtVoice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1, 1, 1, 2),
    _CAal5VccExtVoice_Type()
)
cAal5VccExtVoice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccExtVoice.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccExtVoice.setDescription("Boolean, TRUE if VCC is used to carry voice.")
_CAal5VccExtInF5OamCells_Type = Counter32
_CAal5VccExtInF5OamCells_Object = MibTableColumn
cAal5VccExtInF5OamCells = _CAal5VccExtInF5OamCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1, 1, 1, 3),
    _CAal5VccExtInF5OamCells_Type()
)
cAal5VccExtInF5OamCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccExtInF5OamCells.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccExtInF5OamCells.setDescription("Number of OAM F5 end to end loopback cells received through the VCC.")
_CAal5VccExtOutF5OamCells_Type = Counter32
_CAal5VccExtOutF5OamCells_Object = MibTableColumn
cAal5VccExtOutF5OamCells = _CAal5VccExtOutF5OamCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 1, 1, 1, 4),
    _CAal5VccExtOutF5OamCells_Type()
)
cAal5VccExtOutF5OamCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccExtOutF5OamCells.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccExtOutF5OamCells.setDescription("Number of OAM F5 end to end loopback cells sent through the VCC.")
_CatmxVcl_ObjectIdentity = ObjectIdentity
catmxVcl = _CatmxVcl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2)
)
_CatmxVclOamTable_Object = MibTable
catmxVclOamTable = _CatmxVclOamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1)
)
if mibBuilder.loadTexts:
    catmxVclOamTable.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamTable.setDescription("This table contains Virtual Channel Link (VCL) Oam configuration and state information. This table augments the atmVclTable.")
_CatmxVclOamEntry_Object = MibTableRow
catmxVclOamEntry = _CatmxVclOamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    catmxVclOamEntry.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamEntry.setDescription("This list contains Virtual Channel Link (VCL) configuration and state information beyond that provided by atmVclEntry.")
_CatmxVclOamLoopbackFreq_Type = Unsigned32
_CatmxVclOamLoopbackFreq_Object = MibTableColumn
catmxVclOamLoopbackFreq = _CatmxVclOamLoopbackFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 1),
    _CatmxVclOamLoopbackFreq_Type()
)
catmxVclOamLoopbackFreq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamLoopbackFreq.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamLoopbackFreq.setUnits("seconds")
if mibBuilder.loadTexts:
    catmxVclOamLoopbackFreq.setDescription("Specifies OAM loopback frequency.")
_CatmxVclOamRetryFreq_Type = Unsigned32
_CatmxVclOamRetryFreq_Object = MibTableColumn
catmxVclOamRetryFreq = _CatmxVclOamRetryFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 2),
    _CatmxVclOamRetryFreq_Type()
)
catmxVclOamRetryFreq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamRetryFreq.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamRetryFreq.setUnits("seconds")
if mibBuilder.loadTexts:
    catmxVclOamRetryFreq.setDescription("Specifies OAM retry polling frequency.")
_CatmxVclOamUpRetryCount_Type = Unsigned32
_CatmxVclOamUpRetryCount_Object = MibTableColumn
catmxVclOamUpRetryCount = _CatmxVclOamUpRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 3),
    _CatmxVclOamUpRetryCount_Type()
)
catmxVclOamUpRetryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamUpRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamUpRetryCount.setDescription("Specifies OAM retry count before declaring a VC is up.")
_CatmxVclOamDownRetryCount_Type = Unsigned32
_CatmxVclOamDownRetryCount_Object = MibTableColumn
catmxVclOamDownRetryCount = _CatmxVclOamDownRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 4),
    _CatmxVclOamDownRetryCount_Type()
)
catmxVclOamDownRetryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamDownRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamDownRetryCount.setDescription("Specifies OAM retry count before declaring a VC is down.")
_CatmxVclOamEndCCActCount_Type = Unsigned32
_CatmxVclOamEndCCActCount_Object = MibTableColumn
catmxVclOamEndCCActCount = _CatmxVclOamEndCCActCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 5),
    _CatmxVclOamEndCCActCount_Type()
)
catmxVclOamEndCCActCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamEndCCActCount.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamEndCCActCount.setDescription("Specifies OAM End-to-end Continuity check (CC) Activation retry count.")
_CatmxVclOamEndCCDeActCount_Type = Unsigned32
_CatmxVclOamEndCCDeActCount_Object = MibTableColumn
catmxVclOamEndCCDeActCount = _CatmxVclOamEndCCDeActCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 6),
    _CatmxVclOamEndCCDeActCount_Type()
)
catmxVclOamEndCCDeActCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamEndCCDeActCount.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamEndCCDeActCount.setDescription("Specifies OAM End-to-end Continuity check (CC) Deactivation retry count.")
_CatmxVclOamEndCCRetryFreq_Type = Unsigned32
_CatmxVclOamEndCCRetryFreq_Object = MibTableColumn
catmxVclOamEndCCRetryFreq = _CatmxVclOamEndCCRetryFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 7),
    _CatmxVclOamEndCCRetryFreq_Type()
)
catmxVclOamEndCCRetryFreq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamEndCCRetryFreq.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamEndCCRetryFreq.setUnits("seconds")
if mibBuilder.loadTexts:
    catmxVclOamEndCCRetryFreq.setDescription("Specifies OAM End-to-end Continuity check (CC) Activation/Deactivation retry frequency.")
_CatmxVclOamSegCCActCount_Type = Unsigned32
_CatmxVclOamSegCCActCount_Object = MibTableColumn
catmxVclOamSegCCActCount = _CatmxVclOamSegCCActCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 8),
    _CatmxVclOamSegCCActCount_Type()
)
catmxVclOamSegCCActCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamSegCCActCount.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamSegCCActCount.setDescription("Specifies OAM Segment Continuity check (CC) Activation retry count.")
_CatmxVclOamSegCCDeActCount_Type = Unsigned32
_CatmxVclOamSegCCDeActCount_Object = MibTableColumn
catmxVclOamSegCCDeActCount = _CatmxVclOamSegCCDeActCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 9),
    _CatmxVclOamSegCCDeActCount_Type()
)
catmxVclOamSegCCDeActCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamSegCCDeActCount.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamSegCCDeActCount.setDescription("Specifies OAM Segment Continuity check (CC) Deactivation retry count.")
_CatmxVclOamSegCCRetryFreq_Type = Unsigned32
_CatmxVclOamSegCCRetryFreq_Object = MibTableColumn
catmxVclOamSegCCRetryFreq = _CatmxVclOamSegCCRetryFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 10),
    _CatmxVclOamSegCCRetryFreq_Type()
)
catmxVclOamSegCCRetryFreq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamSegCCRetryFreq.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamSegCCRetryFreq.setUnits("seconds")
if mibBuilder.loadTexts:
    catmxVclOamSegCCRetryFreq.setDescription("Specifies OAM Segment Continuity check (CC) Activation/Deactivation retry frequency.")


class _CatmxVclOamManage_Type(TruthValue):
    """Custom type catmxVclOamManage based on TruthValue"""
    defaultValue = 2


_CatmxVclOamManage_Type.__name__ = "TruthValue"
_CatmxVclOamManage_Object = MibTableColumn
catmxVclOamManage = _CatmxVclOamManage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 11),
    _CatmxVclOamManage_Type()
)
catmxVclOamManage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    catmxVclOamManage.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamManage.setDescription("Specifies OAM Enable/Disable on the VC. true(1) indicates that OAM is enabled on the VC. false(2) indicates that OAM is disabled on the VC.")


class _CatmxVclOamLoopBkStatus_Type(Integer32):
    """Custom type catmxVclOamLoopBkStatus based on Integer32"""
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
        *(("disabled", 1),
          ("sent", 2),
          ("received", 3),
          ("failed", 4))
    )


_CatmxVclOamLoopBkStatus_Type.__name__ = "Integer32"
_CatmxVclOamLoopBkStatus_Object = MibTableColumn
catmxVclOamLoopBkStatus = _CatmxVclOamLoopBkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 12),
    _CatmxVclOamLoopBkStatus_Type()
)
catmxVclOamLoopBkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamLoopBkStatus.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamLoopBkStatus.setDescription("Indicates OAM loopback status of the VC. disabled(1) -- No OAMs on this VC. sent(2) -- OAM sent, waiting for echo. received(3) -- OAM received from target. failed(4) -- Last OAM did not return.")


class _CatmxVclOamVcState_Type(Integer32):
    """Custom type catmxVclOamVcState based on Integer32"""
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
        *(("downRetry", 1),
          ("verified", 2),
          ("notVerified", 3),
          ("upRetry", 4),
          ("aisRDI", 5),
          ("aisOut", 6),
          ("notManaged", 7))
    )


_CatmxVclOamVcState_Type.__name__ = "Integer32"
_CatmxVclOamVcState_Object = MibTableColumn
catmxVclOamVcState = _CatmxVclOamVcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 13),
    _CatmxVclOamVcState_Type()
)
catmxVclOamVcState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamVcState.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamVcState.setDescription("Indicates the state of VC OAM. downRetry(1) -- Loopback failed. Retry sending loopbacks with retry frequency. VC is up. verified(2) -- Loopback is successful. notVerified(3) -- Not verified by loopback, AIS/RDI conditions are cleared. upRetry(4) -- Retry successive loopbacks. VC is down. aisRDI(5) -- Received AIS/RDI. Loopback are not sent in this state. aisOut(6) -- Sending AIS. Loopback and reply are not sent in this state. notManaged(7) -- VC is not managed by OAM.")
_CatmxVclOamEndCCStatus_Type = OamCCStatus
_CatmxVclOamEndCCStatus_Object = MibTableColumn
catmxVclOamEndCCStatus = _CatmxVclOamEndCCStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 14),
    _CatmxVclOamEndCCStatus_Type()
)
catmxVclOamEndCCStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamEndCCStatus.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamEndCCStatus.setDescription("Indicates OAM End-to-end Continuity check (CC) status.")
_CatmxVclOamSegCCStatus_Type = OamCCStatus
_CatmxVclOamSegCCStatus_Object = MibTableColumn
catmxVclOamSegCCStatus = _CatmxVclOamSegCCStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 15),
    _CatmxVclOamSegCCStatus_Type()
)
catmxVclOamSegCCStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamSegCCStatus.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamSegCCStatus.setDescription("Indicates OAM Segment Continuity check (CC) status.")
_CatmxVclOamEndCCVcState_Type = OamCCVcState
_CatmxVclOamEndCCVcState_Object = MibTableColumn
catmxVclOamEndCCVcState = _CatmxVclOamEndCCVcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 16),
    _CatmxVclOamEndCCVcState_Type()
)
catmxVclOamEndCCVcState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamEndCCVcState.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamEndCCVcState.setDescription("Indicates OAM End-to-end Continuity check (CC) VC state.")
_CatmxVclOamSegCCVcState_Type = OamCCVcState
_CatmxVclOamSegCCVcState_Object = MibTableColumn
catmxVclOamSegCCVcState = _CatmxVclOamSegCCVcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 17),
    _CatmxVclOamSegCCVcState_Type()
)
catmxVclOamSegCCVcState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamSegCCVcState.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamSegCCVcState.setDescription("Indicates OAM Segment Continuity check (CC) VC state.")
_CatmxVclOamCellsReceived_Type = Counter32
_CatmxVclOamCellsReceived_Object = MibTableColumn
catmxVclOamCellsReceived = _CatmxVclOamCellsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 18),
    _CatmxVclOamCellsReceived_Type()
)
catmxVclOamCellsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamCellsReceived.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamCellsReceived.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamCellsReceived.setDescription("Indicates the number of OAM cells received on this VC.")
_CatmxVclOamCellsSent_Type = Counter32
_CatmxVclOamCellsSent_Object = MibTableColumn
catmxVclOamCellsSent = _CatmxVclOamCellsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 19),
    _CatmxVclOamCellsSent_Type()
)
catmxVclOamCellsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamCellsSent.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamCellsSent.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamCellsSent.setDescription("Indicates the number of OAM cells sent on this VC.")
_CatmxVclOamCellsDropped_Type = Counter32
_CatmxVclOamCellsDropped_Object = MibTableColumn
catmxVclOamCellsDropped = _CatmxVclOamCellsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 20),
    _CatmxVclOamCellsDropped_Type()
)
catmxVclOamCellsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamCellsDropped.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamCellsDropped.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamCellsDropped.setDescription("Indicates the number of OAM cells dropped on this VC.")
_CatmxVclOamInF5ais_Type = Counter32
_CatmxVclOamInF5ais_Object = MibTableColumn
catmxVclOamInF5ais = _CatmxVclOamInF5ais_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 21),
    _CatmxVclOamInF5ais_Type()
)
catmxVclOamInF5ais.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamInF5ais.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamInF5ais.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamInF5ais.setDescription("Indicates the number of received OAM F5 Alarm Indication Signal (AIS) cells from the VC.")
_CatmxVclOamOutF5ais_Type = Counter32
_CatmxVclOamOutF5ais_Object = MibTableColumn
catmxVclOamOutF5ais = _CatmxVclOamOutF5ais_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 22),
    _CatmxVclOamOutF5ais_Type()
)
catmxVclOamOutF5ais.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamOutF5ais.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamOutF5ais.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamOutF5ais.setDescription("Indicates the number of transmitted OAM F5 Alarm Indication Signal (AIS) cells to the VC.")
_CatmxVclOamInF5rdi_Type = Counter32
_CatmxVclOamInF5rdi_Object = MibTableColumn
catmxVclOamInF5rdi = _CatmxVclOamInF5rdi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 23),
    _CatmxVclOamInF5rdi_Type()
)
catmxVclOamInF5rdi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamInF5rdi.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamInF5rdi.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamInF5rdi.setDescription("Indicates the number of received OAM F5 Remote Detection Indication (RDI) cells from the VC.")
_CatmxVclOamOutF5rdi_Type = Counter32
_CatmxVclOamOutF5rdi_Object = MibTableColumn
catmxVclOamOutF5rdi = _CatmxVclOamOutF5rdi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 1, 2, 1, 1, 24),
    _CatmxVclOamOutF5rdi_Type()
)
catmxVclOamOutF5rdi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    catmxVclOamOutF5rdi.setStatus("current")
if mibBuilder.loadTexts:
    catmxVclOamOutF5rdi.setUnits("cells")
if mibBuilder.loadTexts:
    catmxVclOamOutF5rdi.setDescription("Indicates the number of transmitted OAM F5 Remote Detection Indication (RDI) cells to the VC.")
_CiscoAal5ExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAal5ExtMIBConformance = _CiscoAal5ExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2)
)
_CiscoAal5ExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAal5ExtMIBCompliances = _CiscoAal5ExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2, 1)
)
_CiscoAal5ExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAal5ExtMIBGroups = _CiscoAal5ExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2, 2)
)
aal5VccEntry.registerAugmentions(
    ("CISCO-ATM-EXT-MIB",
     "cAal5VccExtEntry")
)
cAal5VccExtEntry.setIndexNames(*aal5VccEntry.getIndexNames())
atmVclEntry.registerAugmentions(
    ("CISCO-ATM-EXT-MIB",
     "catmxVclOamEntry")
)
catmxVclOamEntry.setIndexNames(*atmVclEntry.getIndexNames())

# Managed Objects groups

ciscoAal5ExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2, 2, 1)
)
ciscoAal5ExtMIBGroup.setObjects(
      *(("CISCO-ATM-EXT-MIB", "cAal5VccExtCompEnabled"),
        ("CISCO-ATM-EXT-MIB", "cAal5VccExtVoice"),
        ("CISCO-ATM-EXT-MIB", "cAal5VccExtInF5OamCells"),
        ("CISCO-ATM-EXT-MIB", "cAal5VccExtOutF5OamCells"))
)
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBGroup.setDescription("A collection of objects providing AAL5 related parameters.")

ciscoAtmExtVclOamGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2, 2, 2)
)
ciscoAtmExtVclOamGroup.setObjects(
      *(("CISCO-ATM-EXT-MIB", "catmxVclOamLoopbackFreq"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamRetryFreq"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamUpRetryCount"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamDownRetryCount"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamEndCCActCount"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamEndCCDeActCount"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamEndCCRetryFreq"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamSegCCActCount"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamSegCCDeActCount"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamSegCCRetryFreq"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamManage"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamLoopBkStatus"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamVcState"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamEndCCStatus"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamSegCCStatus"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamEndCCVcState"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamSegCCVcState"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamCellsReceived"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamCellsSent"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamCellsDropped"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamInF5ais"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamOutF5ais"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamInF5rdi"),
        ("CISCO-ATM-EXT-MIB", "catmxVclOamOutF5rdi"))
)
if mibBuilder.loadTexts:
    ciscoAtmExtVclOamGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmExtVclOamGroup.setDescription("A collection of objects providing Virtual Channel Link (VCL) OAM configuration and state information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAal5ExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2, 1, 1)
)
ciscoAal5ExtMIBCompliance.setObjects(
    ("CISCO-ATM-EXT-MIB", "ciscoAal5ExtMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBCompliance.setDescription("This compliance is deprecated in favour of ciscoAal5ExtMIBComplianceRev1. The compliance statement for entities which implement this Cisco AAL5 Extention MIB and support data compression or voice features.")

ciscoAal5ExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 88, 2, 1, 2)
)
ciscoAal5ExtMIBComplianceRev1.setObjects(
      *(("CISCO-ATM-EXT-MIB", "ciscoAal5ExtMIBGroup"),
        ("CISCO-ATM-EXT-MIB", "ciscoAtmExtVclOamGroup"))
)
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBComplianceRev1.setDescription("The compliance statement for entities which implement CISCO-ATM-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-EXT-MIB",
    **{"OamCCStatus": OamCCStatus,
       "OamCCVcState": OamCCVcState,
       "ciscoAtmExtMIB": ciscoAtmExtMIB,
       "ciscoAtmExtMIBObjects": ciscoAtmExtMIBObjects,
       "cAal5VccExtMIBObjects": cAal5VccExtMIBObjects,
       "cAal5VccExtTable": cAal5VccExtTable,
       "cAal5VccExtEntry": cAal5VccExtEntry,
       "cAal5VccExtCompEnabled": cAal5VccExtCompEnabled,
       "cAal5VccExtVoice": cAal5VccExtVoice,
       "cAal5VccExtInF5OamCells": cAal5VccExtInF5OamCells,
       "cAal5VccExtOutF5OamCells": cAal5VccExtOutF5OamCells,
       "catmxVcl": catmxVcl,
       "catmxVclOamTable": catmxVclOamTable,
       "catmxVclOamEntry": catmxVclOamEntry,
       "catmxVclOamLoopbackFreq": catmxVclOamLoopbackFreq,
       "catmxVclOamRetryFreq": catmxVclOamRetryFreq,
       "catmxVclOamUpRetryCount": catmxVclOamUpRetryCount,
       "catmxVclOamDownRetryCount": catmxVclOamDownRetryCount,
       "catmxVclOamEndCCActCount": catmxVclOamEndCCActCount,
       "catmxVclOamEndCCDeActCount": catmxVclOamEndCCDeActCount,
       "catmxVclOamEndCCRetryFreq": catmxVclOamEndCCRetryFreq,
       "catmxVclOamSegCCActCount": catmxVclOamSegCCActCount,
       "catmxVclOamSegCCDeActCount": catmxVclOamSegCCDeActCount,
       "catmxVclOamSegCCRetryFreq": catmxVclOamSegCCRetryFreq,
       "catmxVclOamManage": catmxVclOamManage,
       "catmxVclOamLoopBkStatus": catmxVclOamLoopBkStatus,
       "catmxVclOamVcState": catmxVclOamVcState,
       "catmxVclOamEndCCStatus": catmxVclOamEndCCStatus,
       "catmxVclOamSegCCStatus": catmxVclOamSegCCStatus,
       "catmxVclOamEndCCVcState": catmxVclOamEndCCVcState,
       "catmxVclOamSegCCVcState": catmxVclOamSegCCVcState,
       "catmxVclOamCellsReceived": catmxVclOamCellsReceived,
       "catmxVclOamCellsSent": catmxVclOamCellsSent,
       "catmxVclOamCellsDropped": catmxVclOamCellsDropped,
       "catmxVclOamInF5ais": catmxVclOamInF5ais,
       "catmxVclOamOutF5ais": catmxVclOamOutF5ais,
       "catmxVclOamInF5rdi": catmxVclOamInF5rdi,
       "catmxVclOamOutF5rdi": catmxVclOamOutF5rdi,
       "ciscoAal5ExtMIBConformance": ciscoAal5ExtMIBConformance,
       "ciscoAal5ExtMIBCompliances": ciscoAal5ExtMIBCompliances,
       "ciscoAal5ExtMIBCompliance": ciscoAal5ExtMIBCompliance,
       "ciscoAal5ExtMIBComplianceRev1": ciscoAal5ExtMIBComplianceRev1,
       "ciscoAal5ExtMIBGroups": ciscoAal5ExtMIBGroups,
       "ciscoAal5ExtMIBGroup": ciscoAal5ExtMIBGroup,
       "ciscoAtmExtVclOamGroup": ciscoAtmExtVclOamGroup}
)
