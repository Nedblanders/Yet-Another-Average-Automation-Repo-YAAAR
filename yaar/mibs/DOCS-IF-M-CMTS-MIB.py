# SNMP MIB module (DOCS-IF-M-CMTS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-IF-M-CMTS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:26:14 2026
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

(clabProjDocsis,) = mibBuilder.importSymbols(
    "CLAB-DEF-MIB",
    "clabProjDocsis")

(TenthdBmV,) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "TenthdBmV")

(docsQosServiceFlowId,) = mibBuilder.importSymbols(
    "DOCS-QOS-MIB",
    "docsQosServiceFlowId")

(PhysicalIndex,
 PhysicalIndexOrZero,
 entPhysicalAlias,
 entPhysicalAssetID,
 entPhysicalClass,
 entPhysicalSerialNum,
 entityGeneralGroup,
 entityLogical2Group,
 entityMappingGroup,
 entityPhysical2Group,
 entityPhysical3Group,
 entityPhysicalGroup) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "PhysicalIndexOrZero",
    "entPhysicalAlias",
    "entPhysicalAssetID",
    "entPhysicalClass",
    "entPhysicalSerialNum",
    "entityGeneralGroup",
    "entityLogical2Group",
    "entityMappingGroup",
    "entityPhysical2Group",
    "entityPhysical3Group",
    "entityPhysicalGroup")

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(SnmpTagValue,) = mibBuilder.importSymbols(
    "SNMP-TARGET-MIB",
    "SnmpTagValue")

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
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

docsIfMCmtsMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6)
)
if mibBuilder.loadTexts:
    docsIfMCmtsMib.setRevisions(
        ("2005-11-16 00:00",
         "2005-08-05 00:00")
    )
if mibBuilder.loadTexts:
    docsIfMCmtsMib.setLastUpdated("200511160000Z")
if mibBuilder.loadTexts:
    docsIfMCmtsMib.setOrganization("Cable Television Laboratories, Inc")
if mibBuilder.loadTexts:
    docsIfMCmtsMib.setContactInfo("Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, Colorado 80027-9750 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    docsIfMCmtsMib.setDescription("This MIB module contains the management objects for the configuration and management of the External PHY interface (DEPI) of the M-CMTS architecture (Modular CMTS).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_DocsIfMCmtsNotifications_ObjectIdentity = ObjectIdentity
docsIfMCmtsNotifications = _DocsIfMCmtsNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 0)
)
_DocsIfMCmtsObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsObjects = _DocsIfMCmtsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1)
)
_DocsIfMCmtsBaseObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsBaseObjects = _DocsIfMCmtsBaseObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 1)
)
_DocsIfMCmtsBaseAdmin_ObjectIdentity = ObjectIdentity
docsIfMCmtsBaseAdmin = _DocsIfMCmtsBaseAdmin_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsIfMCmtsBaseAdmin.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsBaseAdmin.setDescription("Registration point for M-CMTS characterization of PHY parameters dependencies.")
_DocsPHYParamFixValue_ObjectIdentity = ObjectIdentity
docsPHYParamFixValue = _DocsPHYParamFixValue_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsPHYParamFixValue.setStatus("current")
if mibBuilder.loadTexts:
    docsPHYParamFixValue.setDescription("Indicates that this PHY parameter is fix and cannot be changed.")
_DocsPHYParamSameValue_ObjectIdentity = ObjectIdentity
docsPHYParamSameValue = _DocsPHYParamSameValue_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 1, 1, 2)
)
if mibBuilder.loadTexts:
    docsPHYParamSameValue.setStatus("current")
if mibBuilder.loadTexts:
    docsPHYParamSameValue.setDescription("Indicates that the PHY parameter value is the same for the elements in a dependency group; thus, a change in the PHY parameter of an element in the group will change the PHY parameter value in the other elements of the dependency group.")
_DocsPHYParamAdjacentValues_ObjectIdentity = ObjectIdentity
docsPHYParamAdjacentValues = _DocsPHYParamAdjacentValues_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 1, 1, 3)
)
if mibBuilder.loadTexts:
    docsPHYParamAdjacentValues.setStatus("current")
if mibBuilder.loadTexts:
    docsPHYParamAdjacentValues.setDescription("Indicates that the PHY parameter has an adjacency or sequence pattern for the elements in a dependency group e.g., A group of channels all using J.83 Annex A, may set frequencies in the group by setting a 6 MHz spacing between the channels in the group. Vendors may rather use a more detailed vendor-specific OBJECT-IDENTITY or a table pointer to describe this type of PHY parameter adjacencies.")
_DocsPHYParamFrequencyRange_ObjectIdentity = ObjectIdentity
docsPHYParamFrequencyRange = _DocsPHYParamFrequencyRange_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 1, 1, 4)
)
if mibBuilder.loadTexts:
    docsPHYParamFrequencyRange.setStatus("current")
if mibBuilder.loadTexts:
    docsPHYParamFrequencyRange.setDescription("This object indicates that the frequency in a group ID is constrained to a frequency range. Vendors may extend the MIB construct containing this reference to detail such constraints or rather use a more detailed vendor-specific OBJECT-IDENTITY or a table pointer to describe the frequency range supported.")
_DocsIfMCmtsCoreObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsCoreObjects = _DocsIfMCmtsCoreObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 2)
)
_DocsIfMCmtsCoreDownstreamTable_Object = MibTable
docsIfMCmtsCoreDownstreamTable = _DocsIfMCmtsCoreDownstreamTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 2, 1)
)
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamTable.setDescription("M-CMTS Core extensions for the DOCSIS RFI Downstream docsIfDownstreamTable.")
_DocsIfMCmtsCoreDownstreamEntry_Object = MibTableRow
docsIfMCmtsCoreDownstreamEntry = _DocsIfMCmtsCoreDownstreamEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 2, 1, 1)
)
docsIfMCmtsCoreDownstreamEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamEntry.setDescription("A conceptual row for this table. There is a corresponding entry for each entry of docsIfDownstreamChannelTable.")


class _DocsIfMCmtsCoreDownstreamType_Type(Integer32):
    """Custom type docsIfMCmtsCoreDownstreamType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("integrated", 1),
          ("external", 2))
    )


_DocsIfMCmtsCoreDownstreamType_Type.__name__ = "Integer32"
_DocsIfMCmtsCoreDownstreamType_Object = MibTableColumn
docsIfMCmtsCoreDownstreamType = _DocsIfMCmtsCoreDownstreamType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 2, 1, 1, 1),
    _DocsIfMCmtsCoreDownstreamType_Type()
)
docsIfMCmtsCoreDownstreamType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamType.setDescription("The value 'integrated' means the Downstream Interface is integrated to the DOCSIS MAC interface. This type corresponds to the legacy DOCSIS Downstream Interface of ifType 128. The value 'external' indicates a Downstream External Interface that is associated to a QAM channel by mechanisms like a DEPI session.")


class _DocsIfMCmtsCoreDownstreamPhyDependencies_Type(Bits):
    """Custom type docsIfMCmtsCoreDownstreamPhyDependencies based on Bits"""
    defaultHexValue = "00000000"

    namedValues = NamedValues(
        *(("frequency", 0),
          ("bandwidth", 1),
          ("power", 2),
          ("modulation", 3),
          ("interleaver", 4),
          ("j83Annex", 5),
          ("symbolRate", 6),
          ("mute", 7))
    )

_DocsIfMCmtsCoreDownstreamPhyDependencies_Type.__name__ = "Bits"
_DocsIfMCmtsCoreDownstreamPhyDependencies_Object = MibTableColumn
docsIfMCmtsCoreDownstreamPhyDependencies = _DocsIfMCmtsCoreDownstreamPhyDependencies_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 2, 1, 1, 2),
    _DocsIfMCmtsCoreDownstreamPhyDependencies_Type()
)
docsIfMCmtsCoreDownstreamPhyDependencies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamPhyDependencies.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDownstreamPhyDependencies.setDescription("The PHY parameters being flagged in the DEPI session as DEPI TSID group dependencies. A value of all bits on zero indicates no TSID group dependencies for PHY parameters. If this object value is the zero length string , indicates no DEPI session is configured for the M-CMTS Downstream interface or the Downstream interface is of the type 'integrated'.")
_DocsIfMCmtsEqamObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsEqamObjects = _DocsIfMCmtsEqamObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3)
)
_DocsIfMCmtsEqamDownstreamTable_Object = MibTable
docsIfMCmtsEqamDownstreamTable = _DocsIfMCmtsEqamDownstreamTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1)
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamTable.setDescription("M-CMTS EQAM extensions for the DOCSIS RFI Downstream docsIfDownstreamTable.")
_DocsIfMCmtsEqamDownstreamEntry_Object = MibTableRow
docsIfMCmtsEqamDownstreamEntry = _DocsIfMCmtsEqamDownstreamEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1)
)
docsIfMCmtsEqamDownstreamEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamEntry.setDescription("A conceptual row for this table.")


class _DocsIfMCmtsEqamDownstreamTSID_Type(Unsigned32):
    """Custom type docsIfMCmtsEqamDownstreamTSID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIfMCmtsEqamDownstreamTSID_Type.__name__ = "Unsigned32"
_DocsIfMCmtsEqamDownstreamTSID_Object = MibTableColumn
docsIfMCmtsEqamDownstreamTSID = _DocsIfMCmtsEqamDownstreamTSID_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 1),
    _DocsIfMCmtsEqamDownstreamTSID_Type()
)
docsIfMCmtsEqamDownstreamTSID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamTSID.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamTSID.setDescription("Represents the TSID value for the QAM channel of this M-CMTS Downstream Interface. The value '0' indicates no TSID is being configured in the EQAM device for this interface entry.")


class _DocsIfMCmtsEqamDownstreamPhyDependencies_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamPhyDependencies based on Bits"""
    defaultHexValue = "00000000"

    namedValues = NamedValues(
        *(("frequency", 0),
          ("bandwidth", 1),
          ("power", 2),
          ("modulation", 3),
          ("interleaver", 4),
          ("j83Annex", 5),
          ("symbolRate", 6),
          ("mute", 7))
    )

_DocsIfMCmtsEqamDownstreamPhyDependencies_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamPhyDependencies_Object = MibTableColumn
docsIfMCmtsEqamDownstreamPhyDependencies = _DocsIfMCmtsEqamDownstreamPhyDependencies_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 2),
    _DocsIfMCmtsEqamDownstreamPhyDependencies_Type()
)
docsIfMCmtsEqamDownstreamPhyDependencies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamPhyDependencies.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamPhyDependencies.setDescription("The summary of the M-CMTS Downstream Interface dependencies based on the constraints of docsIfMCmtsEqamGroupDependencyEntry. A BIT position set to '1' indicates the PHY parameter belongs to a dependency group (DEPI TSID group). The opposite, a BIT position set to '0', indicates the QAM channel does not belong to a dependency group.")


class _DocsIfMCmtsEqamDownstreamDevicePhyParamLock_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamDevicePhyParamLock based on Bits"""
    namedValues = NamedValues(
        *(("frequency", 0),
          ("bandwidth", 1),
          ("power", 2),
          ("modulation", 3),
          ("interleaver", 4),
          ("j83Annex", 5),
          ("symbolRate", 6),
          ("mute", 7))
    )

_DocsIfMCmtsEqamDownstreamDevicePhyParamLock_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamDevicePhyParamLock_Object = MibTableColumn
docsIfMCmtsEqamDownstreamDevicePhyParamLock = _DocsIfMCmtsEqamDownstreamDevicePhyParamLock_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 3),
    _DocsIfMCmtsEqamDownstreamDevicePhyParamLock_Type()
)
docsIfMCmtsEqamDownstreamDevicePhyParamLock.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamDevicePhyParamLock.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamDevicePhyParamLock.setDescription("Indicates if by design the QAM Channel is directly configurable. This BIT set is derived from the dependency group a QAM channel belongs where docsIfMCmtsEqamGroupDependencyType is equal to docsPHYParamFixValue When a specific BIT is set to '1', the PHY parameter in docsIfMCmtsDepiSessionConfigTable is locked for SNMP SETs, returning 'notWritable' on SET attempts. When a specific BIT is set to '0', the PHY parameter in docsIfMCmtsDepiSessionConfigTable is processed. Note that when a BIT is set to '0' an SNMP SET as described above may affect the PHY parameter in other QAM channels as described in docsIfMCmtsEqamGroupDependencyTable or rejected with error 'wrongValue' based on the constrains indicated by the EQAM capabilities docsIfMCmtsEqamDownstreamCapabilitiesTable of DOCS-If-M-CMTS-MIB. This object contains information that is used to signal 'lock' PHY parameters to other entities via interfaces such as DEPI and ERMI.")


class _DocsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock based on Bits"""
    namedValues = NamedValues(
        *(("frequency", 0),
          ("bandwidth", 1),
          ("power", 2),
          ("modulation", 3),
          ("interleaver", 4),
          ("j83Annex", 5),
          ("symbolRate", 6),
          ("mute", 7))
    )

_DocsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock_Object = MibTableColumn
docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock = _DocsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 4),
    _DocsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock_Type()
)
docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock.setDescription("Administrative configuration of lock bits for EQAM channels PHY parameters. A BIT set of this object is meaningful when the same BIT set in docsIfMCmtsEqamDownstreamDevicePhyParamLock is set to '0'. Therefore, a SET to this object when the entry value of docsIfMCmtsEqamDownstreamDevicePhyParamLock is set to '1' returns error 'wrongValue'. When a PHY parameter BIT in this object is set to '1' the QAM channel PHY parameter in docsIfMCmtsDepiSessionConfigTable is locked for SNMP SETs returning error 'notWritable' on those attempts. Sets to this object could be complex; as a rule of thumb, SNMP agents ignore bits that are not recognized (e.g., extensions). An attempt to set BITs while docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock is set to '1' is rejected and the error code 'wrongValue' is returned.")


class _DocsIfMCmtsEqamDownstreamAllocationType_Type(Integer32):
    """Custom type docsIfMCmtsEqamDownstreamAllocationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("docsisOnly", 1),
          ("videoOnly", 2),
          ("any", 3))
    )


_DocsIfMCmtsEqamDownstreamAllocationType_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamDownstreamAllocationType_Object = MibTableColumn
docsIfMCmtsEqamDownstreamAllocationType = _DocsIfMCmtsEqamDownstreamAllocationType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 5),
    _DocsIfMCmtsEqamDownstreamAllocationType_Type()
)
docsIfMCmtsEqamDownstreamAllocationType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationType.setDescription("Indicates the mechanisms authorized to reserve and control this M-CMTS Downstream interface. When configured to 'docsisOnly' indicates that it can be allocated only to serve data over DOCSIS. When configured to 'videoOnly' indicates that it can be allocated only to video services and not for Data over DOCSIS. 'any' indicates the M-CMTS Downstream Interface can be reserved for DOCSIS or video services.")


class _DocsIfMCmtsEqamDownstreamAllocationStatus_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamAllocationStatus based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("docsisDepi", 1),
          ("docsisErm", 2),
          ("videoErm", 3))
    )

_DocsIfMCmtsEqamDownstreamAllocationStatus_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamAllocationStatus_Object = MibTableColumn
docsIfMCmtsEqamDownstreamAllocationStatus = _DocsIfMCmtsEqamDownstreamAllocationStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 6),
    _DocsIfMCmtsEqamDownstreamAllocationStatus_Type()
)
docsIfMCmtsEqamDownstreamAllocationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationStatus.setReference("DEPI L2TP ERM RTSP section 7")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationStatus.setDescription("Indicates the service(s) the M-CMTS Downstream Interface is allocated for. 'other' BIT set to '1' indicates the resource is currently allocated to DOCSIS and/or Video services by a proprietary mechanism. 'docsisDepi' BIT set to '1' indicates the DEPI Control mechanism is currently in use in the M-CMTS Downstream Interface allocation, e.g., an L2TPv3 DEPI Session. 'docsisErm' indicates that ERM Resource Allocation Interface is being used in the M-CMTS Downstream Interface allocation. 'video' indicates the resource is currently allocated by a video control plane using an extension of the M-CMTS ERM Resource Control Plane. All BITs set to zero or a zero-length octet string indicates the M-CMTS Downstream Interface is available for allocation constrained to the type of resource allocation referenced by docsIfMCmtsEqamDownstreamAllocationType. It may be the case where several BITs are set to '1' simultaneously: The most common case is 'docsisDepi' and 'docsisERM' BITs. In this situation, the ERM has allocated the QAM channel and the DEPI Session handles optional parameters configuration and/or in-band link status. Combinations like 'docsisDepi' and 'videoERM' may indicate concurrent services, which is vendor specific.")


class _DocsIfMCmtsEqamDownstreamAllocationTimeout_Type(Unsigned32):
    """Custom type docsIfMCmtsEqamDownstreamAllocationTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_DocsIfMCmtsEqamDownstreamAllocationTimeout_Type.__name__ = "Unsigned32"
_DocsIfMCmtsEqamDownstreamAllocationTimeout_Object = MibTableColumn
docsIfMCmtsEqamDownstreamAllocationTimeout = _DocsIfMCmtsEqamDownstreamAllocationTimeout_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 7),
    _DocsIfMCmtsEqamDownstreamAllocationTimeout_Type()
)
docsIfMCmtsEqamDownstreamAllocationTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamAllocationTimeout.setDescription("Indicates the number of seconds the EQAM device waits before advertising the QAM channel resource is idle and/or accepting a session establishment from a different control plane to the previous one. As a side effect, the entry in docsIfMCmtsDepiSessionConfigTable is aged out and destroyed only after the expiration of this reservation timeout. A value zero makes the resource available immediately for allocation to others. Note that not explicit indefinite timeout needs to be defined to indicate exclusive allocation to a requester. The EQAM device can support this condition for example by configuring restricted access to certain Resource Allocation control plane to a particular IP host in the form of source IP or authentication mechanisms.")


class _DocsIfMCmtsEqamDownstreamDRRPAdvertizing_Type(TruthValue):
    """Custom type docsIfMCmtsEqamDownstreamDRRPAdvertizing based on TruthValue"""
    defaultValue = 1


_DocsIfMCmtsEqamDownstreamDRRPAdvertizing_Type.__name__ = "TruthValue"
_DocsIfMCmtsEqamDownstreamDRRPAdvertizing_Object = MibTableColumn
docsIfMCmtsEqamDownstreamDRRPAdvertizing = _DocsIfMCmtsEqamDownstreamDRRPAdvertizing_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 8),
    _DocsIfMCmtsEqamDownstreamDRRPAdvertizing_Type()
)
docsIfMCmtsEqamDownstreamDRRPAdvertizing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamDRRPAdvertizing.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamDRRPAdvertizing.setDescription("Indicates when a QAM channel resource should be advertised via DRRP (DOCSIS Resource Registration Protocol) to an Edge Resource Manager (ERM). This Object is useful when a device is allocated for instance to DOCSIS only by a static reservation (docsIfMCmtsEqamDownstreamAllocationType 'docsisOnly'). It means an Edge Resource Manager won't have this QAM channel resource available allocate upon requests from different entities. Note that DRRP currently does not signal EQAM resources as reserved for a particular service. The MIB objects docsIfMCmtsEqamDownstreamDRRPAdvertizing and docsIfMCmtsEqamDownstreamAllocationType are used primarily to statically reserve QAM channels and prevent its allocation by dynamic means such ERM or some other existing mechanisms. Therefore, caution is needed when setting this object to 'true' since the allocation Type docsIfMCmtsEqamDownstreamAllocationType is not known by ERMs with DRRP support.")
_DocsIfMCmtsEqamDownstreamUdpPortMapping_Type = InetPortNumber
_DocsIfMCmtsEqamDownstreamUdpPortMapping_Object = MibTableColumn
docsIfMCmtsEqamDownstreamUdpPortMapping = _DocsIfMCmtsEqamDownstreamUdpPortMapping_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 1, 1, 9),
    _DocsIfMCmtsEqamDownstreamUdpPortMapping_Type()
)
docsIfMCmtsEqamDownstreamUdpPortMapping.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamUdpPortMapping.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamUdpPortMapping.setDescription("The UDP Port within a L2TPv3 Session PDU the EQAM uses to map DEPI flows to the EQAM channels associated to this table entry. When the EQAM device does not support UDP port mapping to DEPI flows, this object reports the value 1701 (the default UDP port when M-CMTS Initiates a DEPI session with L2TPv3 header over UDP).")
_DocsIfMCmtsEqamDownstreamCapabilitiesTable_Object = MibTable
docsIfMCmtsEqamDownstreamCapabilitiesTable = _DocsIfMCmtsEqamDownstreamCapabilitiesTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2)
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabilitiesTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabilitiesTable.setDescription("This table contains the QAM channel capabilities for the M-CMTS Downstream Interface PHY parameters in the EQAM device.")
_DocsIfMCmtsEqamDownstreamCapabilitiesEntry_Object = MibTableRow
docsIfMCmtsEqamDownstreamCapabilitiesEntry = _DocsIfMCmtsEqamDownstreamCapabilitiesEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1)
)
docsIfMCmtsEqamDownstreamCapabilitiesEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabilitiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabilitiesEntry.setDescription("A conceptual row for this table.")


class _DocsIfMCmtsEqamDownstreamCapabFrequency_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabFrequency based on Bits"""
    namedValues = NamedValues(
        *(("eqamDependency", 0),
          ("adjacentChannel", 1),
          ("adjacentChannelOrder", 2))
    )

_DocsIfMCmtsEqamDownstreamCapabFrequency_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabFrequency_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabFrequency = _DocsIfMCmtsEqamDownstreamCapabFrequency_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 1),
    _DocsIfMCmtsEqamDownstreamCapabFrequency_Type()
)
docsIfMCmtsEqamDownstreamCapabFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabFrequency.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabFrequency.setDescription("The QAM channel frequency capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel frequency value has dependencies with other QAM channels and an entry that includes this QAM channel is in in docsIfMCmtsEqamGroupDependencyTable for the PHY parameter 'frequency'. 'adjacentChannel' BIT set to '1' indicates the QAM channel frequencies in the dependency group (DEPI TSID group) are adjacent and constrained in a frequency range based on the number of QAM channels in the dependency group. 'adjacentChannelOrder' BIT set to '1' indicates the QAM channel frequency adjacency is based in the QAM channel sequence like entPhysicalParentRelPos in EntPhysicalTable or other vendor sequence. e.g., a dependency group of four QAM channels with 'adjacentChannelOrder' BIT set to '1': The 4th QAM channel in the sequence gets a frequency assignment f + 1*bandwidth when the frequency value of the 3rd QAM channel in the sequence is set to f. Similarly the 1st QAM channel in the sequence gets a frequency assignment of f - 2*bandwidth and the 2nd QAM channels gets a frequency of f -1*bandwidth. 'adjacentChannel' 'adjacentChannelOrder' BITs may be set to '1' when a dependency group includes the QAM channel of this M-CMTS Downstream interface and the value of the object docsIfMCmtsEqamGroupDependencyType is docsPHYParamAdjacentValues. 'adjacentChannel' BIT may be set to '1' if 'eqamDependency' BIT is set to '1'. The same way, 'adjacentChannelOrder' BIT may be set to '1' and implies 'adjacentChannel' BIT is set to '1'.")


class _DocsIfMCmtsEqamDownstreamCapabBandwidth_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabBandwidth based on Bits"""
    namedValues = NamedValues(
        *(("eqamDependency", 0),
          ("chan6Mhz", 1),
          ("chan8Mhz", 2))
    )

_DocsIfMCmtsEqamDownstreamCapabBandwidth_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabBandwidth_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabBandwidth = _DocsIfMCmtsEqamDownstreamCapabBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 2),
    _DocsIfMCmtsEqamDownstreamCapabBandwidth_Type()
)
docsIfMCmtsEqamDownstreamCapabBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabBandwidth.setDescription("The QAM channel Bandwidth capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel bandwidth value has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. 'chan6Mhz' set to '1' indicates 6 MHz channel width support. 'chan8Mhz' set to '1' indicates 8 MHz channel width support. When 'eqamDependency' BIT is set to '1', a set to the channel bandwidth PHY parameter of a QAM channels in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue), sets the same channel bandwidth value to all QAM channels in the dependency group.")


class _DocsIfMCmtsEqamDownstreamCapabPower_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabPower based on Bits"""
    namedValues = NamedValues(
        ("eqamDependency", 0)
    )

_DocsIfMCmtsEqamDownstreamCapabPower_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabPower_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabPower = _DocsIfMCmtsEqamDownstreamCapabPower_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 3),
    _DocsIfMCmtsEqamDownstreamCapabPower_Type()
)
docsIfMCmtsEqamDownstreamCapabPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabPower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabPower.setDescription("The QAM channel Power capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel power value has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. When 'eqamDependency' BIT is set to '1', a set to the power level PHY parameter of a QAM channels in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue), sets the same power level to all QAM channels in the dependency group.")


class _DocsIfMCmtsEqamDownstreamCapabModulation_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabModulation based on Bits"""
    namedValues = NamedValues(
        *(("eqamDependency", 0),
          ("qam64", 1),
          ("qam256", 2))
    )

_DocsIfMCmtsEqamDownstreamCapabModulation_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabModulation_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabModulation = _DocsIfMCmtsEqamDownstreamCapabModulation_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 4),
    _DocsIfMCmtsEqamDownstreamCapabModulation_Type()
)
docsIfMCmtsEqamDownstreamCapabModulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabModulation.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabModulation.setDescription("The QAM channel Modulation capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel modulation value has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. 'qam64' set to '1' indicates 64 QAM modulation support. 'qam256' set to '1' indicates 256 QAM modulation support. When 'eqamDependency' BIT is set to '1', a set to the modulation PHY parameter of a QAM channels in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue), sets the same modulation type to all QAM channels in the dependency group.")


class _DocsIfMCmtsEqamDownstreamCapabInterleaver_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabInterleaver based on Bits"""
    namedValues = NamedValues(
        *(("eqamDependency", 0),
          ("taps8Increment16", 1),
          ("taps16Increment8", 2),
          ("taps32Increment4", 3),
          ("taps64Increment2", 4),
          ("taps128Increment1", 5),
          ("taps12increment17", 6),
          ("taps128increment2", 7),
          ("taps128increment3", 8),
          ("taps128increment4", 9),
          ("taps128increment5", 10),
          ("taps128increment6", 11),
          ("taps128increment7", 12),
          ("taps128increment8", 13))
    )

_DocsIfMCmtsEqamDownstreamCapabInterleaver_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabInterleaver_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabInterleaver = _DocsIfMCmtsEqamDownstreamCapabInterleaver_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 5),
    _DocsIfMCmtsEqamDownstreamCapabInterleaver_Type()
)
docsIfMCmtsEqamDownstreamCapabInterleaver.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabInterleaver.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabInterleaver.setDescription("The QAM channel Interleaver capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel interleave value has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. 'taps8Increment16' set to '1' indicates the support of j = 8, i = 16 interleave. 'taps16Increment8' set to '1' indicates the support of j = 16, i = 8 interleave. 'taps32Increment4' set to '1' indicates the support of j = 32, i = 4 interleave. 'taps64Increment2' set to '1' indicates the support of j = 64, i = 2 interleave. 'taps128Increment1' set to '1' indicates the support of j = 128, i = 1 interleave. 'taps12increment17' set to '1' indicates the support of j = 12, i = 17 interleave. 'tabs128increment2' set to '1' indicates the support of j = 128, i = 2 interleave. 'tabs128increment3' set to '1' indicates the support of j = 128, i = 3 interleave. 'tabs128increment4' set to '1' indicates the support of j = 128, i = 4 interleave. 'tabs128increment5' set to '1' indicates the support of j = 128, i = 5 interleave. 'tabs128increment6' set to '1' indicates the support of j = 128, i = 6 interleave. 'tabs128increment7' set to '1' indicates the support of j = 128, i = 7 interleave. 'tabs128increment8' set to '1' indicates the support of j = 128, i = 8 interleave. When 'eqamDependency' BIT is set to '1', a set to the interleave PHY parameter of a QAM channels in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue), sets the same Interleave value to all QAM channels in the dependency group.")


class _DocsIfMCmtsEqamDownstreamCapabJ83Annex_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabJ83Annex based on Bits"""
    namedValues = NamedValues(
        *(("eqamDependency", 0),
          ("annexA", 1),
          ("annexB", 2),
          ("annexC", 3))
    )

_DocsIfMCmtsEqamDownstreamCapabJ83Annex_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabJ83Annex_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabJ83Annex = _DocsIfMCmtsEqamDownstreamCapabJ83Annex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 6),
    _DocsIfMCmtsEqamDownstreamCapabJ83Annex_Type()
)
docsIfMCmtsEqamDownstreamCapabJ83Annex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabJ83Annex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabJ83Annex.setDescription("The QAM channel J.83 Annex Capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel J.83 Annex value has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. 'annexA' set to '1' indicates J.83 Annex A support. 'annexB' set to '1' indicates J.83 Annex B support. 'annexC' set to '1' indicates J.83 Annex C support. When 'eqamDependency' BIT is set to '1', a set to the J.83 Annex PHY parameter of a QAM channels in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue), sets the same J.83 Annex value to all QAM channels in the dependency group.")


class _DocsIfMCmtsEqamDownstreamCapabConcurrentServices_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabConcurrentServices based on Bits"""
    namedValues = NamedValues(
        *(("eqamDependency", 0),
          ("videoAndDocsis", 1))
    )

_DocsIfMCmtsEqamDownstreamCapabConcurrentServices_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabConcurrentServices_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabConcurrentServices = _DocsIfMCmtsEqamDownstreamCapabConcurrentServices_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 7),
    _DocsIfMCmtsEqamDownstreamCapabConcurrentServices_Type()
)
docsIfMCmtsEqamDownstreamCapabConcurrentServices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabConcurrentServices.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabConcurrentServices.setDescription("The QAM channel Concurrent Services Capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel is part of a dependency group that supports concurrent services mode as indicated in docsIfMCmtsEqamGroupDependencyTable. 'videoAndDocsis' BIT set to '1' indicates video transport and DOCSIS transport can be supported simultaneously. Video and DOCSIS transport service types are described in docsIfMCmtsEqamDownstreamCapabServicesTransport.")


class _DocsIfMCmtsEqamDownstreamCapabServicesTransport_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabServicesTransport based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("mpeg2OverIP", 1),
          ("dmpt", 2),
          ("psp", 3))
    )

_DocsIfMCmtsEqamDownstreamCapabServicesTransport_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabServicesTransport_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabServicesTransport = _DocsIfMCmtsEqamDownstreamCapabServicesTransport_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 8),
    _DocsIfMCmtsEqamDownstreamCapabServicesTransport_Type()
)
docsIfMCmtsEqamDownstreamCapabServicesTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabServicesTransport.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabServicesTransport.setDescription("The QAM channel Services transports modes Capabilities. 'eqamDependency' BIT set to '1' indicates the QAM channel Service transport type has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. 'mpeg2OverIP' set to '1' indicates video transports as conventional VoD is supported (known as MPT mode, MPEG-2 transport). 'dmpt' set to 1 indicates DOCSIS MPT mode (D-MPT) support. 'psp' set to 1 indicates DOCSIS Packet Streaming Protocol mode (PSP) support. When 'eqamDependency' BIT is set to '1', a request to set a QAM channel to a service type in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue) may be rejected.")


class _DocsIfMCmtsEqamDownstreamCapabMuting_Type(Bits):
    """Custom type docsIfMCmtsEqamDownstreamCapabMuting based on Bits"""
    namedValues = NamedValues(
        ("eqamDependency", 0)
    )

_DocsIfMCmtsEqamDownstreamCapabMuting_Type.__name__ = "Bits"
_DocsIfMCmtsEqamDownstreamCapabMuting_Object = MibTableColumn
docsIfMCmtsEqamDownstreamCapabMuting = _DocsIfMCmtsEqamDownstreamCapabMuting_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 2, 1, 9),
    _DocsIfMCmtsEqamDownstreamCapabMuting_Type()
)
docsIfMCmtsEqamDownstreamCapabMuting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabMuting.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDownstreamCapabMuting.setDescription("The QAM channel muting capabilities. 'eqamDependency' BIT set to '1' indicates the EQAM Mute state has dependencies with other QAM channels as indicated in docsIfMCmtsEqamGroupDependencyTable. When 'eqamDependency' BIT is set to '1', a request to mute a QAM channels in a dependency group (with docsIfMCmtsEqamGroupDependencyType set to docsPHYParamSameValue), sets all QAM channels in the dependency group to mute.")
_DocsIfMCmtsEqamGroupDependencyTable_Object = MibTable
docsIfMCmtsEqamGroupDependencyTable = _DocsIfMCmtsEqamGroupDependencyTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 3)
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyTable.setDescription("This table describes the rules that identify groups of QAM channels with PHY parameters dependencies. A PHY parameter dependency group means that a set to a QAM channel parameter may affect the value of other QAM Channels in the group. TSID is a broadcast term borrowed by the M-CMTS architecture to represent a unique identifier of QAM channels in the M-CMTS architecture. TSID Group is the DEPI concept of a set of QAM channels with a PHY parameter dependency. This module refers to TSID group as a PHY dependency Group. This table uses the ENTITY-MIB physical component structure to allows the managed system to describe the QAM channels' PHY parameters dependencies. A management entity can use the information from this table to generate the DEPI TSID Groups. Examples of PHY dependencies could be usage of adjacent frequencies, or QAM channels of RF ports restricted, or same interleaver value, modulation and J.83 Annex value. Additional details and rules to describe the PHY parameter dependency is indicated in docsIfMCmtsEqamGroupDependencyType. Vendors may extend via other MIB modules the usage of docsIfMCmtsEqamGroupDependencyType.")
_DocsIfMCmtsEqamGroupDependencyEntry_Object = MibTableRow
docsIfMCmtsEqamGroupDependencyEntry = _DocsIfMCmtsEqamGroupDependencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 3, 1)
)
docsIfMCmtsEqamGroupDependencyEntry.setIndexNames(
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGroupDependencyPhyParam"),
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGroupDependencyPhysicalIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyEntry.setDescription("A conceptual row of this table. QAM channels are modeled as PhysicalClass 'port' from the ENTITY-MIB. An QAM channel can be represented as part of an entity MIB containment tree as follows: chassis(EQAM device) .container(EQAM Slot) .module(field-replaceable-module) .module ( Physical RF spigot) . port (QAM channel) PhysicalClass 'stack' is left optional and not included as a reference or examples for this table. Based on the hardware capabilities the Agent will create entries in this table including the entPhysicalEntry of the close element to the root (e.g., up to 'chassis' or 'stack') including the PHY parameter of the dependency as part of the entry index The Aggregation is then defined as all the QAM channels (entity PhysicalClass = 'port') below the tree as indicated in entyPhysicalContainsTable. Logical or software dependencies of the QAM channels PHY parameters in addition to the hardware dependency entries can be present and MUST persist to system re-initialization. The storage realization of hardware dependent entries are 'permanent' or 'readOnly'. The storage realization of logical dependency entries is 'nonVolatile'. PHY parameters dependencies being logically defined may be present in this table but its configuration is outside of the scope of this MIB Module, including the definition of simulated Physical components such backplane types or modules accomplish its logical grouping. PHY parameters with no Physical entities associated in this table indicates no PHY dependencies for certain groups of QAM channels. Administrative changes to the docsIfMCmtsEqamGroupDependencyPhyParamLock are preserved in non-volatile memory upon system re-initialization. Note that any change in the system due to the insertion or removal or components will reset to factory default the entries associated to those components. An entry in this table is reflected in the MIB object docsIfMExtDownstreamTSIDGroupPhyParamFlag for individual QAM channels. A recursive method to find the PHY dependency group of an QAM channel A, PHY parameter X is as follows: The parent tree of QAM channel A is recursively calculated by navigating entyPhysicalContainsTable from bottom to top Pi(P1..Pn) The list Mj (M1..Mn) of docsIfMCmtsEqamGroupDependencyPhysicalIndex represents the values from this table with PHY parameter docsIfMCmtsEqamGroupDependencyPhyParam X and/or 'all' The list Qi (Q1..n) is the list of matches of Mi in Pi Qi with the lower position in the entyPhysicalContainsTable is selected Qy and My is the group criteria selected. All QAM channels Bi below My are candidates of being in the dependency group. Each Bi is verified as A for its own BPi parent tree to verify that in effect My is the lowest denominator in Mi BPi intersection to become part of the Dependency Group of A.")


class _DocsIfMCmtsEqamGroupDependencyPhyParam_Type(Integer32):
    """Custom type docsIfMCmtsEqamGroupDependencyPhyParam based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
        *(("noDependencies", 0),
          ("all", 1),
          ("frequency", 2),
          ("bandwidth", 3),
          ("power", 4),
          ("modulation", 5),
          ("interleave", 6),
          ("annex", 7),
          ("symbolRate", 8),
          ("mute", 9))
    )


_DocsIfMCmtsEqamGroupDependencyPhyParam_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamGroupDependencyPhyParam_Object = MibTableColumn
docsIfMCmtsEqamGroupDependencyPhyParam = _DocsIfMCmtsEqamGroupDependencyPhyParam_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 3, 1, 1),
    _DocsIfMCmtsEqamGroupDependencyPhyParam_Type()
)
docsIfMCmtsEqamGroupDependencyPhyParam.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyPhyParam.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyPhyParam.setDescription("This object represents the type of DOCSIS PHY parameter that may have dependencies when setting an individual object in the dependency group. The value 'all' may be used as a wildcard to indicate all PHY parameters. The other enumeration values are DOCSIS PHY parameters. The opposite to 'all' is 'noDependencies', which indicates no dependencies in PHY parameters, but is only used to indicate no dependencies across all the EQAM device. Thus, when used, 'notDependencies' is accompanied by docsIfMCmtsEqamGroupDependencyPhysicalIndex '0' as the only entry in the table. In this way it is clearly distinguished when an EQAM device has dependencies instead of an empty table.")
_DocsIfMCmtsEqamGroupDependencyPhysicalIndex_Type = PhysicalIndexOrZero
_DocsIfMCmtsEqamGroupDependencyPhysicalIndex_Object = MibTableColumn
docsIfMCmtsEqamGroupDependencyPhysicalIndex = _DocsIfMCmtsEqamGroupDependencyPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 3, 1, 2),
    _DocsIfMCmtsEqamGroupDependencyPhysicalIndex_Type()
)
docsIfMCmtsEqamGroupDependencyPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyPhysicalIndex.setDescription("Indicates the physical element from where the PHY parameter dependency for QAM channels applies. All the QAM channels elements under this Physical index will belong to a dependency group of the specified PHY parameter.")


class _DocsIfMCmtsEqamGroupDependencyGroupID_Type(Unsigned32):
    """Custom type docsIfMCmtsEqamGroupDependencyGroupID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_DocsIfMCmtsEqamGroupDependencyGroupID_Type.__name__ = "Unsigned32"
_DocsIfMCmtsEqamGroupDependencyGroupID_Object = MibTableColumn
docsIfMCmtsEqamGroupDependencyGroupID = _DocsIfMCmtsEqamGroupDependencyGroupID_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 3, 1, 3),
    _DocsIfMCmtsEqamGroupDependencyGroupID_Type()
)
docsIfMCmtsEqamGroupDependencyGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyGroupID.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyGroupID.setDescription("The internal ID assigned for the QAM channels in the dependency group. The value of this object is unique in the scope of the PHY parameter being mapped.")
_DocsIfMCmtsEqamGroupDependencyType_Type = AutonomousType
_DocsIfMCmtsEqamGroupDependencyType_Object = MibTableColumn
docsIfMCmtsEqamGroupDependencyType = _DocsIfMCmtsEqamGroupDependencyType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 3, 1, 4),
    _DocsIfMCmtsEqamGroupDependencyType_Type()
)
docsIfMCmtsEqamGroupDependencyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGroupDependencyType.setDescription("The description of the type of dependency associated with this dependency group. Basic type of dependencies are docsPHYParamSameValue, docsPHYParamAdjacentValues, docsPHYParamFrequencyRange. Vendors may define their own rules and policies to describe their implementation dependency definitions such as RowPointers to table entries or OBJECT-IDENTITY clauses. If the dependency is not described this object is set to zeroDotZero, although the dependency does exist.")
_DocsIfMCmtsEqamGlobCfgDownTable_Object = MibTable
docsIfMCmtsEqamGlobCfgDownTable = _DocsIfMCmtsEqamGlobCfgDownTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4)
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownTable.setDescription("A Table for setting multiple parameters of multiple QAM channels. Creating an entry in this table will set automatically all QAM Channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex in entPhysicalContainsTable to the parameter values specified during the row creation. docsIfMCmtsEqamGlobCfgDownPhysicalIndex MUST be a valid Physical index of entPhysicalTable. The ways to configure QAM channels parameters are: 1) Globally. Using this table, docsIfMCmtsEqamGlobCfgDownTable 2) Directly. Using docsIfMCmtsEqamDownstreamTable and docsIfDownstreamChannelTable to change parameters and lock status of individual QAM channels. In general an entry in this table will set the parameters of QAM channels of the containment tree recursively the same way as doing directly as described in 2)above. It means, potentially there could be rejections based on locked parameters and/or PHY dependencies that prevent the sets. The row creation in this table is not rejected or set in 'inactive' or 'notInService' state due individual QAM channels in the group failures due the global set, instead, an error status is reported per entry. The processing of the entries in this table (e.g., at system initialization) is sequential; therefore, it could be overlapping rules based on the containment tree level of the entries.")
_DocsIfMCmtsEqamGlobCfgDownEntry_Object = MibTableRow
docsIfMCmtsEqamGlobCfgDownEntry = _DocsIfMCmtsEqamGlobCfgDownEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1)
)
docsIfMCmtsEqamGlobCfgDownEntry.setIndexNames(
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownEntry.setDescription("The index of this table. Entries in this table persist after system re-initalization. It is common to have 'holes' in this table since not all the parameters associated with a QAM channel might be desired of global set, therefore, columnar values do not handle default values for entry creation.")
_DocsIfMCmtsEqamGlobCfgDownIndex_Type = Unsigned32
_DocsIfMCmtsEqamGlobCfgDownIndex_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownIndex = _DocsIfMCmtsEqamGlobCfgDownIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 1),
    _DocsIfMCmtsEqamGlobCfgDownIndex_Type()
)
docsIfMCmtsEqamGlobCfgDownIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownIndex.setDescription("The unique identifier of entries in this table.")
_DocsIfMCmtsEqamGlobCfgDownPhysicalIndex_Type = PhysicalIndexOrZero
_DocsIfMCmtsEqamGlobCfgDownPhysicalIndex_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownPhysicalIndex = _DocsIfMCmtsEqamGlobCfgDownPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 2),
    _DocsIfMCmtsEqamGlobCfgDownPhysicalIndex_Type()
)
docsIfMCmtsEqamGlobCfgDownPhysicalIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownPhysicalIndex.setDescription("The ENTITY-MIB Physical Index that includes the QAM channels associated to the global parameter being set. The QAM Channels covered by this global set are those linked to the entPhysicalContainsTable containment tree starting at the value of this object. The value '0' indicates all containment elements in the managed system.")


class _DocsIfMCmtsEqamGlobCfgDownBandwidth_Type(Integer32):
    """Custom type docsIfMCmtsEqamGlobCfgDownBandwidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(6000000, 6000000),
        ValueRangeConstraint(8000000, 8000000),
    )


_DocsIfMCmtsEqamGlobCfgDownBandwidth_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamGlobCfgDownBandwidth_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownBandwidth = _DocsIfMCmtsEqamGlobCfgDownBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 3),
    _DocsIfMCmtsEqamGlobCfgDownBandwidth_Type()
)
docsIfMCmtsEqamGlobCfgDownBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownBandwidth.setUnits("hertz")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownBandwidth.setDescription("The object for global configuration of Downstream channel bandwidth of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. A set to this object is reflected in docsIfDownChannelWidth of the QAM channels being set. The syntax of this object is Integer32 to maintain the same type of docsIfDownChannelWidth as initially defined in RFC 2670.")
_DocsIfMCmtsEqamGlobCfgDownPower_Type = TenthdBmV
_DocsIfMCmtsEqamGlobCfgDownPower_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownPower = _DocsIfMCmtsEqamGlobCfgDownPower_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 4),
    _DocsIfMCmtsEqamGlobCfgDownPower_Type()
)
docsIfMCmtsEqamGlobCfgDownPower.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownPower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownPower.setUnits("dBmV")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownPower.setDescription("The object for global configuration of Downstream channel Power Level of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. A set to this object is reflected in docsIfDownChannelPower of the QAM channels being set.")


class _DocsIfMCmtsEqamGlobCfgDownModulation_Type(Integer32):
    """Custom type docsIfMCmtsEqamGlobCfgDownModulation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("qam64", 3),
          ("qam256", 4))
    )


_DocsIfMCmtsEqamGlobCfgDownModulation_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamGlobCfgDownModulation_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownModulation = _DocsIfMCmtsEqamGlobCfgDownModulation_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 5),
    _DocsIfMCmtsEqamGlobCfgDownModulation_Type()
)
docsIfMCmtsEqamGlobCfgDownModulation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownModulation.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownModulation.setDescription("The object for global configuration of Downstream channel modulation of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. A set to this object is reflected in docsIfDownChannelModulation of the QAM channels being set. Values '1' and '2' are not used, only '3'and '4' to maintain compatibility with docsIfDownChannelModulation enumeration values initially defined in RFC 2670.")


class _DocsIfMCmtsEqamGlobCfgDownInterleave_Type(Integer32):
    """Custom type docsIfMCmtsEqamGlobCfgDownInterleave based on Integer32"""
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
              9,
              10,
              11,
              12,
              13,
              14,
              15)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("taps8Increment16", 3),
          ("taps16Increment8", 4),
          ("taps32Increment4", 5),
          ("taps64Increment2", 6),
          ("taps128Increment1", 7),
          ("taps12increment17", 8),
          ("tabs128increment2", 9),
          ("tabs128increment3", 10),
          ("tabs128increment4", 11),
          ("tabs128increment5", 12),
          ("tabs128increment6", 13),
          ("tabs128increment7", 14),
          ("tabs128increment8", 15))
    )


_DocsIfMCmtsEqamGlobCfgDownInterleave_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamGlobCfgDownInterleave_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownInterleave = _DocsIfMCmtsEqamGlobCfgDownInterleave_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 6),
    _DocsIfMCmtsEqamGlobCfgDownInterleave_Type()
)
docsIfMCmtsEqamGlobCfgDownInterleave.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownInterleave.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownInterleave.setDescription("The object for global configuration of Downstream channel interleave of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. A set to this object is reflected in docsIfDownChannelInterleave of the QAM channels being set. Values are defined as follows: 64QAM/256QAM 'taps8Increment16' : protection 5.9/4.1 usec, latency .22/.15 msec 'taps16Increment8' : protection 12/8.2 usec, latency .48/.33 msec 'taps32Increment4' : protection 24/16 usec, latency .98/.68 msec 'taps64Increment2' : protection 47/33 usec, latency 2/1.4 msec 'taps128Increment1' : protection 95/66 usec, latency 4/2.8 msec 'taps12increment17' : protection 18/14 usec, latency 0.43/0.32 msec Values below are not defined for DOCSIS RFI MIB for docsIfDownChannelInterleave. The EQAM Channel supports these values for video services (see docsIfMCmtsEqamDownstreamCapabInterleaver specific EQAM supported values). 'tabs128increment2' : protection 190/132 usec, latency 8/5.6 msec 'tabs128increment3' : protection 285/198 usec, latency 12/8.4 msec 'tabs128increment4' : protection 379/264 usec, latency 16/11 msec 'tabs128increment5' : protection 474/330 usec, latency 20/14 msec 'tabs128increment6' : protection 569/396 usec, latency 24/17 msec 'tabs128increment7' : protection 664/462 usec, latency 28/19 msec 'tabs128increment8' : protection 759/528 usec, latency 32/22 msec Setting this object without setting docsIfMCmtsEqamGlogCfgDownAnnex may end up with particular QAM channels set rejections due to incompatible Annex parameters, in which case the error 'errorSetFailures' is reported in docsIfMCmtsEqamGlobCfgDownExecutionCode.")


class _DocsIfMCmtsEqamGlogCfgDownAnnex_Type(Integer32):
    """Custom type docsIfMCmtsEqamGlogCfgDownAnnex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("annexA", 3),
          ("annexB", 4),
          ("annexC", 5))
    )


_DocsIfMCmtsEqamGlogCfgDownAnnex_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamGlogCfgDownAnnex_Object = MibTableColumn
docsIfMCmtsEqamGlogCfgDownAnnex = _DocsIfMCmtsEqamGlogCfgDownAnnex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 7),
    _DocsIfMCmtsEqamGlogCfgDownAnnex_Type()
)
docsIfMCmtsEqamGlogCfgDownAnnex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlogCfgDownAnnex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlogCfgDownAnnex.setDescription("The object for global configuration of Downstream channel J.83 Annex of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. A set to this object is reflected in docsIfDownChannelAnnex of the QAM channels being set. Values '1' and '2' are not used, only '3', '4' and '5' to maintain compatibility with docsIfDownChannelAnnex enumeration values initially defined in RFC 2670. This object set has dependencies with docsIfDownChannelInterleave, docsIfMCmtsEqamGlobCfgDownBandwidth and probably docsIfMCmtsEqamGlobCfgDownSymbolRateM/N, in particular in the rare event of changing the J.83 Annex type for the already configured EQAM. An entry set with an invalid combination of J.83 Annex PHY parameters mentioned above is not executed and reported as error code 'errorNoCommitted' in docsIfMCmtsEqamGlobCfgDownExecutionCode. If an entry sets this object but any of the other J.83 Annex PHY related objects, is missing, the missing parameters are set to a default value only in the case of a change of J.83 Annex type (e.g., setting Annex A when currently in Annex B).")


class _DocsIfMCmtsEqamGlobCfgDownSymbolRateM_Type(Unsigned32):
    """Custom type docsIfMCmtsEqamGlobCfgDownSymbolRateM based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsIfMCmtsEqamGlobCfgDownSymbolRateM_Type.__name__ = "Unsigned32"
_DocsIfMCmtsEqamGlobCfgDownSymbolRateM_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownSymbolRateM = _DocsIfMCmtsEqamGlobCfgDownSymbolRateM_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 8),
    _DocsIfMCmtsEqamGlobCfgDownSymbolRateM_Type()
)
docsIfMCmtsEqamGlobCfgDownSymbolRateM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownSymbolRateM.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownSymbolRateM.setDescription("The object for global configuration of Downstream channel Symbol M factor of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. When setting M and N Symbol Rate parameters, both docsIfMCmtsEqamGlobCfgDownSymbolRateM and docsIfMCmtsEqamGlobCfgDownSymbolRateN objects MUST be present in the entry, otherwise an error code 'notCommitted' is reported in docsIfMCmtsEqamGlobCfgDownExecutionCode of this entry. Setting this object without setting docsIfMCmtsEqamGlogCfgDownAnnex may end up with particular QAM channels set rejections due to incompatible Annex parameters, in which case the error 'errorSetFailures' is reported in docsIfMCmtsEqamGlobCfgDownExecutionCode.")


class _DocsIfMCmtsEqamGlobCfgDownSymbolRateN_Type(Unsigned32):
    """Custom type docsIfMCmtsEqamGlobCfgDownSymbolRateN based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsIfMCmtsEqamGlobCfgDownSymbolRateN_Type.__name__ = "Unsigned32"
_DocsIfMCmtsEqamGlobCfgDownSymbolRateN_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownSymbolRateN = _DocsIfMCmtsEqamGlobCfgDownSymbolRateN_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 9),
    _DocsIfMCmtsEqamGlobCfgDownSymbolRateN_Type()
)
docsIfMCmtsEqamGlobCfgDownSymbolRateN.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownSymbolRateN.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownSymbolRateN.setDescription("The object for global configuration of Downstream channel Symbol M factor of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. When setting M and N Symbol Rate parameters, both docsIfMCmtsEqamGlobCfgDownSymbolRateM and docsIfMCmtsEqamGlobCfgDownSymbolRateN objects MUST be present in the entry, otherwise an error code 'notCommitted' is reported in docsIfMCmtsEqamGlobCfgDownExecutionCode of this entry.")


class _DocsIfMCmtsEqamGlobCfgDownLockParams_Type(Bits):
    """Custom type docsIfMCmtsEqamGlobCfgDownLockParams based on Bits"""
    defaultHexValue = "00000000"

    namedValues = NamedValues(
        *(("frequency", 0),
          ("bandwidth", 1),
          ("power", 2),
          ("modulation", 3),
          ("interleaver", 4),
          ("j83Annex", 5),
          ("symbolRate", 6))
    )

_DocsIfMCmtsEqamGlobCfgDownLockParams_Type.__name__ = "Bits"
_DocsIfMCmtsEqamGlobCfgDownLockParams_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownLockParams = _DocsIfMCmtsEqamGlobCfgDownLockParams_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 10),
    _DocsIfMCmtsEqamGlobCfgDownLockParams_Type()
)
docsIfMCmtsEqamGlobCfgDownLockParams.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownLockParams.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownLockParams.setDescription("The object for global configuration of Downstream channel lock state of the PHY parameters of the QAM channels in the containment tree of docsIfMCmtsEqamGlobCfgDownPhysicalIndex. A locked PHY parameter is blocked for sets via Management or other means such as DEPI session. Setting a BIT to '1' locks the corresponding PHY parameter for configuration, returning error 'wrongValue' on SET attempts until administratively unlocked. A set to this object is reflected in docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock of the QAM channels being set. Note that setting a BIT to '0' does not necessarily grant write access to a PHY parameter, because of existing hardware constraints indicated in docsIfMCmtsEqamDownstreamDevicePhyParamLock.")


class _DocsIfMCmtsEqamGlobCfgDownExecutionCode_Type(Integer32):
    """Custom type docsIfMCmtsEqamGlobCfgDownExecutionCode based on Integer32"""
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
        *(("complete", 1),
          ("errorNoPhysIndex", 2),
          ("errorNoQAMChannels", 3),
          ("errorSetFailures", 4),
          ("errorNoCommitted", 5),
          ("warningDependencies", 6),
          ("errorOther", 7))
    )


_DocsIfMCmtsEqamGlobCfgDownExecutionCode_Type.__name__ = "Integer32"
_DocsIfMCmtsEqamGlobCfgDownExecutionCode_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownExecutionCode = _DocsIfMCmtsEqamGlobCfgDownExecutionCode_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 12),
    _DocsIfMCmtsEqamGlobCfgDownExecutionCode_Type()
)
docsIfMCmtsEqamGlobCfgDownExecutionCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownExecutionCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownExecutionCode.setDescription("Indicates the status of the global configuration entry execution. If different than 'none', represents the last error condition present. 'complete' indicates the Global configuration success with no errors. 'errorNoPhysIndex' indicates the value of docsIfMCmtsEqamGlobCfgDownPhysicalIndex does not exist. 'errorSetFailures' indicates the global set was commit but individual QAM channels reported errors on sets. The counter docsIfMCmtsEqamGlobCfgDownErrorCount is increased for each QAM channel set failure. 'errorNoCommitted' indicates the entry was not committed as sets to the associated QAM channels due to inconsistent PHY parameters. Few possible cases are: - refer to the docsIfMCmtsEqamGlogCfgDownAnnex constraints and related Annex objects as it describes. - setting an unique parameter with wrong syntax, leaving the entry in 'notReady' status See RowStatus Object description. 'warningDependencies' indicates the command was executed and the system may have detected dependencies. This execution code is optional and considered a warning rather than an error, as the management entity can have knowledge about group dependencies prior to setting an entry by inspecting docsIfMCmtsEqamGroupDependencyTable. 'errorOther' indicates an error condition not considered in the above situations. As multiple QAM channels are set only the last error condition is maintained in case of a no 'complete' execution status. A warning condition (e.g., 'warningDependencies' does not override an existing error condition (other enumeration values).")
_DocsIfMCmtsEqamGlobCfgDownErrorsCount_Type = Gauge32
_DocsIfMCmtsEqamGlobCfgDownErrorsCount_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownErrorsCount = _DocsIfMCmtsEqamGlobCfgDownErrorsCount_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 13),
    _DocsIfMCmtsEqamGlobCfgDownErrorsCount_Type()
)
docsIfMCmtsEqamGlobCfgDownErrorsCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownErrorsCount.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownErrorsCount.setDescription("The number of error cases where a QAM channel was not successfully set. This value starts counting at zero any time the global configuration entry is executed. This object is reset back to zero in case of a successful set.")
_DocsIfMCmtsEqamGlobCfgDownRowStatus_Type = RowStatus
_DocsIfMCmtsEqamGlobCfgDownRowStatus_Object = MibTableColumn
docsIfMCmtsEqamGlobCfgDownRowStatus = _DocsIfMCmtsEqamGlobCfgDownRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 4, 1, 14),
    _DocsIfMCmtsEqamGlobCfgDownRowStatus_Type()
)
docsIfMCmtsEqamGlobCfgDownRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamGlobCfgDownRowStatus.setDescription("The status of this conceptual table row entry. In order to create an entry the object docsIfMCmtsEqamGlobCfgDownPhysicalIndex MUST be set This table has 'holes' for all the read-create' objects not specified in the setup. An entry is set to 'active' status if at least one read-create object of the list below is set, otherwise, the entry is in 'notReady' status. docsIfMCmtsEqamGlobCfgDownBandwidth docsIfMCmtsEqamGlobCfgDownPower docsIfMCmtsEqamGlobCfgDownModulation docsIfMCmtsEqamGlobCfgDownInterleave docsIfMCmtsEqamGlogCfgDownAnnex docsIfMCmtsEqamGlobCfgDownSymbolRateM docsIfMCmtsEqamGlobCfgDownSymbolRateN Once an entry is active the QAM channels associated to the docsIfMCmtsEqamGlobCfgDownPhysicalIndex containment tree are set to the parameters specified in the entry. The Entry remains in 'active' row status and the execution status is reported by docsIfMCmtsEqamGlobCfgDownExecutionCode. Setting a previously set object to a new value or specifying an object not initially set during row creation, sets the entry in row status 'notInService'. A set of this object to 'active' triggers again the global configuration action. As a rule, the EQAM device is not expected to track old parameter values. Thus, the set to 'active' of the entry performs the global set of all the old and new parameters defined in the entry. Due to the possible value 'notInService' as a valid configuration state, this entry MUST NOT be aged out when Row Status is 'notInService'.")
_DocsIfMCmtsChannelBlockTable_Object = MibTable
docsIfMCmtsChannelBlockTable = _DocsIfMCmtsChannelBlockTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5)
)
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockTable.setDescription("This table configure attributes of block channels and Controls channel Block Tests. A channel block is an ENTITY-MIB containment of PhysicalClass 'module' that represent an RF connector.")
_DocsIfMCmtsChannelBlockEntry_Object = MibTableRow
docsIfMCmtsChannelBlockEntry = _DocsIfMCmtsChannelBlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1)
)
docsIfMCmtsChannelBlockEntry.setIndexNames(
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsChannelBlockPhysicalIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockEntry.setDescription("The conceptual row entry of this table Entries in this table are created at system Initialization for Block Channels compliant to DRFI Specification. Sets in entries of this table persist after system initialization.")
_DocsIfMCmtsChannelBlockPhysicalIndex_Type = PhysicalIndex
_DocsIfMCmtsChannelBlockPhysicalIndex_Object = MibTableColumn
docsIfMCmtsChannelBlockPhysicalIndex = _DocsIfMCmtsChannelBlockPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1, 1),
    _DocsIfMCmtsChannelBlockPhysicalIndex_Type()
)
docsIfMCmtsChannelBlockPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockPhysicalIndex.setDescription("The Physical Index of the QAM Channel Block.")
_DocsIfMCmtsChannelBlockNumberChannels_Type = Unsigned32
_DocsIfMCmtsChannelBlockNumberChannels_Object = MibTableColumn
docsIfMCmtsChannelBlockNumberChannels = _DocsIfMCmtsChannelBlockNumberChannels_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1, 2),
    _DocsIfMCmtsChannelBlockNumberChannels_Type()
)
docsIfMCmtsChannelBlockNumberChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockNumberChannels.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockNumberChannels.setDescription("The Number of QAM Channels N associated to this entry.")


class _DocsIfMCmtsChannelBlockCfgNumberChannels_Type(Unsigned32):
    """Custom type docsIfMCmtsChannelBlockCfgNumberChannels based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 119),
    )


_DocsIfMCmtsChannelBlockCfgNumberChannels_Type.__name__ = "Unsigned32"
_DocsIfMCmtsChannelBlockCfgNumberChannels_Object = MibTableColumn
docsIfMCmtsChannelBlockCfgNumberChannels = _DocsIfMCmtsChannelBlockCfgNumberChannels_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1, 3),
    _DocsIfMCmtsChannelBlockCfgNumberChannels_Type()
)
docsIfMCmtsChannelBlockCfgNumberChannels.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockCfgNumberChannels.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockCfgNumberChannels.setDescription("The Number of QAM Channels N' to configure for the QAM block. The maximum number of channels per block follows the consideration of maximum number of digital channels in a headend described in the DRFI specification. As a rule N' is valid if is less or equal to N. In addition N minimal requirements consist of even numbers and 1 (one QAM channel per Block Channel). Odd number of QAM channels per Block Channel are of optional implementation. A Set to an invalid value or not supported value returns Error 'wrongValue'.")
_DocsIfMCmtsChannelBlockMute_Type = TruthValue
_DocsIfMCmtsChannelBlockMute_Object = MibTableColumn
docsIfMCmtsChannelBlockMute = _DocsIfMCmtsChannelBlockMute_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1, 4),
    _DocsIfMCmtsChannelBlockMute_Type()
)
docsIfMCmtsChannelBlockMute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockMute.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockMute.setDescription("The Mute control object for the Block Channel A set to this object to 'true' is reflected in ifOperStatus set to 'down' of the QAM channels associated to the block Channel. The opposite, a set to this object to 'false', is not necessarily reflected as ifOperStatus set to 'up' since other interface conditions might prevent such status.")


class _DocsIfMCmtsChannelBlockTestType_Type(Integer32):
    """Custom type docsIfMCmtsChannelBlockTestType based on Integer32"""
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
        *(("noTest", 1),
          ("offOthersNormal", 2),
          ("allOff", 3),
          ("onOthersOff", 4),
          ("cwOnOthersOff", 5),
          ("cwOnOthersNormal", 6),
          ("clockTest", 7))
    )


_DocsIfMCmtsChannelBlockTestType_Type.__name__ = "Integer32"
_DocsIfMCmtsChannelBlockTestType_Object = MibTableColumn
docsIfMCmtsChannelBlockTestType = _DocsIfMCmtsChannelBlockTestType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1, 5),
    _DocsIfMCmtsChannelBlockTestType_Type()
)
docsIfMCmtsChannelBlockTestType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockTestType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockTestType.setDescription("A set of in-service and out-of-service test modes. The value 'noTest'(1) is the normal condition after reinitialization where the QAM channels are expected in operation. 'noTest' It is also used to take out of testing mode a QAM channel within the block. In-service tests modes: 'offOthersNormal' It is the condition where the QAM Channel indicated in docsIfMCmtsChannelBlockTestIfIndex has its carrier suppressed and the other channels in the Block Channel are operational. 'allOff' All QAM channels carriers in the channel block are Suppressed. 'onOthersOff' It is the condition where the QAM channel indicated in docsIfMCmtsChannelBlockTestIfIndex is in operation and the other QAM channels in the channel Block have their carriers suppressed. Out-of-service test modes: 'cwOnOthersOff' It is the condition where the QAM channel indicated in docsIfMCmtsChannelBlockTestIfIndex transmits a continuous wave (CW) while the other QAM channels in the channel Block have their carriers suppressed. 'cwOnOthersNormal' It is the condition where the QAM channel indicated in docsIfMCmtsChannelBlockTestIfIndex transmits a continuous wave (CW) while the other QAM channels in the channel Block are operational. 'clockTest' It is the condition where the QAM channel indicated in docsIfMCmtsChannelBlockTestIfIndex transmits a sequence of alternating -1 and 1 symbols. This object value does not persist after system Reinitialization. The value of this object is meaningless if docsIfMCmtsChannelBlockTestIfIndex is set to zero.")
_DocsIfMCmtsChannelBlockTestIfIndex_Type = InterfaceIndexOrZero
_DocsIfMCmtsChannelBlockTestIfIndex_Object = MibTableColumn
docsIfMCmtsChannelBlockTestIfIndex = _DocsIfMCmtsChannelBlockTestIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 3, 5, 1, 6),
    _DocsIfMCmtsChannelBlockTestIfIndex_Type()
)
docsIfMCmtsChannelBlockTestIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockTestIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsChannelBlockTestIfIndex.setDescription("The ifIndex of the QAM channel to perform the QAM channel test. A Set to a value that does not correspond to a QAM Channel within the Block channel returns error 'wrongValue'. A set to zero stops a current test execution.")
_DocsIfMCmtsDepiObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsDepiObjects = _DocsIfMCmtsDepiObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4)
)
_DocsIfMCmtsDepiSessionObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsDepiSessionObjects = _DocsIfMCmtsDepiSessionObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1)
)
_DocsIfMCmtsDepiSessionConfigTable_Object = MibTable
docsIfMCmtsDepiSessionConfigTable = _DocsIfMCmtsDepiSessionConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1)
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigTable.setDescription("The Control table for the configuration of M-CMTS Downstream Interfaces. The M-CMTS Downstream Interface configuration information is contained in this table. Currently L2TPv3 is the defined tunnel mechanism for DEPI sessions. There may be other DEPI tunnel methods defined in the future. The configuration of entries with docsIfMCmtsDepiSessionConfigMethod equal to 'l2tpControl' follows the rule below: Only one L2TPv3 Control Plane from a M-CMTS Core IP is established per EQAM IP host destination indicated in docsIfMCmtsDepiSessionConfigRemoteAddr. There may be other L2TPv3 Control Plane connections from different M-CMTSs to the same EQAM IP host.")
_DocsIfMCmtsDepiSessionConfigEntry_Object = MibTableRow
docsIfMCmtsDepiSessionConfigEntry = _DocsIfMCmtsDepiSessionConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1)
)
docsIfMCmtsDepiSessionConfigEntry.setIndexNames(
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigEntry.setDescription("A conceptual row for this table. Entries are created by either management operations or other M-CMTS applications or interfaces (e.g., ERMI), the persistence of an entry is indicated in docsIfMCmtsDepiSessionConfigStorage. The DEPI connection mechanism using L2TPv3 is initiated when an entry in this table is set to active. The following conditions apply: o If the M-CMTS L2TPv3 Control Connection with the remote EQAM Host IP in docsIfMCmtsDepiSessionConfigRemoteAddr does not exist, a DEPI L2TPv3 control Connection is created. o There may be cases where the control plane with the EQAM IP host exists or is in progress, (e.g., a previously created entry with same EQAM IP host), thus the M-CMTS MUST avoid multiple L2TP Control Connection State machines. o DEPI L2TPv3 sessions are created based on the TSID value. Only the first entry with row status 'active' with a particular TSID value will try to establish a L2TPv3 session. Other entries with same TSID value return state of 'depiSessionError' in docsIfMCmtsDepiSessionInfoState. Relationships with the DOCSIS MAC domain IfStackTable: This control considers the ability of the M-CMTS to use a manager-specified Downstream interface value for the configuration of the DOCSIS MAC domain downstream interfaces of the M-CMTS architecture. o When docsIfMCmtsDepiSessionConfigCableDownstreamIfIndex is a non-zero value the value of docsIfMCmtsDepiSessionConfigCableMacLayerIfIndex MUST be an existing DOCSIS MAC layer interface. o If an entry in this table already exists for the specified docsIfMCmtsDepiSessionConfigCableDownstreamIfIndex, or corresponds to an ifIndex signaled as 'integrated' in docsIfMCmtsDownstreamType a newly created entry set to active is rejected and reported in docsIfMCmtsDepiSessionInfoState as 'invalidDSInterfaceValue'. o The M-CMTS accepts or rejects the creation of a new table entry based on the possibility of adding a new Downstream interface to the MAC domain. On success it is reported in docsIfMCmtsDownstreamType as 'depiSession'. Relationship with M-CMTS Downstream Interface tables: Setting an entry to active creates or updates (when docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex is provided in the row creation; see the object description for details) the corresponding entry in the following tables: ifTable, docsIfDownstreamChannelTable, docsIfMCmtsCoreDownstreamTable/ docsIfMCmtsEqamDownstreamTable, docsIfMCmtsCoreDownstreamTable, docsIfMCmtsDepiSessionInfoTable, and docsIfMCmtsDepiSessionStatsTable In the EQAM device this table is normally created by the M-CMTS Core initiated DEPI session, although manual configuration may be supported, with the difference that EQAM devices are not required to initiate DEPI sessions. EQAM device Operation of configured entries is not detailed in this MIB module.")


class _DocsIfMCmtsDepiSessionConfigIndex_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionConfigIndex_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigIndex_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigIndex = _DocsIfMCmtsDepiSessionConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 1),
    _DocsIfMCmtsDepiSessionConfigIndex_Type()
)
docsIfMCmtsDepiSessionConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigIndex.setDescription("The index for entries in this conceptual table.")
_DocsIfMCmtsDepiSessionConfigCableMacIfIndex_Type = InterfaceIndexOrZero
_DocsIfMCmtsDepiSessionConfigCableMacIfIndex_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigCableMacIfIndex = _DocsIfMCmtsDepiSessionConfigCableMacIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 2),
    _DocsIfMCmtsDepiSessionConfigCableMacIfIndex_Type()
)
docsIfMCmtsDepiSessionConfigCableMacIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigCableMacIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigCableMacIfIndex.setDescription("Defines the MAC domain (ifType docsCableMaclayer)on which the DEPI Session is being set for an existing M-CMTS Downstream interface. This object MUST be set to a valid DOCSIS MAC layer interface in order to make the entry active.")


class _DocsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex_Type(InterfaceIndexOrZero):
    """Custom type docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_DocsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_DocsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex = _DocsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 3),
    _DocsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex_Type()
)
docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex.setDescription("Defines the Downstream channel index on which the DEPI Session is being set. The set of this object is optional. When this object is not specified the M-CMTS is expected to generate an internal value with its corresponding ifStackTable dependencies at the time or making this entry active. When setting this value to a non-zero value, this object and docsIfMCmtsDepiSessionConfigCableMacIfIndex MUST correspond to a valid Cable and MCmtsDownstream interfaces pair from the ifStackTable. A set to an ifIndex corresponding to an ifType 128 (docsCableDownstream Interface) won't allow to turn the entry active.")


class _DocsIfMCmtsDepiSessionConfigAddrType_Type(InetAddressType):
    """Custom type docsIfMCmtsDepiSessionConfigAddrType based on InetAddressType"""
    defaultValue = 1


_DocsIfMCmtsDepiSessionConfigAddrType_Type.__name__ = "InetAddressType"
_DocsIfMCmtsDepiSessionConfigAddrType_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigAddrType = _DocsIfMCmtsDepiSessionConfigAddrType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 4),
    _DocsIfMCmtsDepiSessionConfigAddrType_Type()
)
docsIfMCmtsDepiSessionConfigAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigAddrType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigAddrType.setDescription("The type of InetAddress for docsIfMCmtsDepiSessionConfigLocalAddr and docsIfMCmtsDepiSessionConfigRemoteAddr.")


class _DocsIfMCmtsDepiSessionConfigLocalAddr_Type(InetAddress):
    """Custom type docsIfMCmtsDepiSessionConfigLocalAddr based on InetAddress"""
    defaultHexValue = ""


_DocsIfMCmtsDepiSessionConfigLocalAddr_Type.__name__ = "InetAddress"
_DocsIfMCmtsDepiSessionConfigLocalAddr_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigLocalAddr = _DocsIfMCmtsDepiSessionConfigLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 5),
    _DocsIfMCmtsDepiSessionConfigLocalAddr_Type()
)
docsIfMCmtsDepiSessionConfigLocalAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigLocalAddr.setDescription("The InetAddress of the local entity the DEPI Session is set.")


class _DocsIfMCmtsDepiSessionConfigRemoteAddr_Type(InetAddress):
    """Custom type docsIfMCmtsDepiSessionConfigRemoteAddr based on InetAddress"""
    defaultHexValue = ""


_DocsIfMCmtsDepiSessionConfigRemoteAddr_Type.__name__ = "InetAddress"
_DocsIfMCmtsDepiSessionConfigRemoteAddr_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigRemoteAddr = _DocsIfMCmtsDepiSessionConfigRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 6),
    _DocsIfMCmtsDepiSessionConfigRemoteAddr_Type()
)
docsIfMCmtsDepiSessionConfigRemoteAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigRemoteAddr.setDescription("The InetAddress of the remote peer the DEPI Session is set.")


class _DocsIfMCmtsDepiSessionConfigL2TPv3HeaderType_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionConfigL2TPv3HeaderType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ip", 1),
          ("udp", 2))
    )


_DocsIfMCmtsDepiSessionConfigL2TPv3HeaderType_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionConfigL2TPv3HeaderType_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigL2TPv3HeaderType = _DocsIfMCmtsDepiSessionConfigL2TPv3HeaderType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 7),
    _DocsIfMCmtsDepiSessionConfigL2TPv3HeaderType_Type()
)
docsIfMCmtsDepiSessionConfigL2TPv3HeaderType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigL2TPv3HeaderType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigL2TPv3HeaderType.setDescription("Indicates the type of L2TPv3 header being configured for the DEPI session. The value 'ip' means L2TPv3 Header Over IP The value 'udp' means L2TPv3 Header Over UDP. A M-CMTS Core initiates a DEPI session with L2TPv3 over UDP using the port number 1701 as destination port. The EQAM replies may modify its UDP source port as indicated in the L2TPv3 RFC to convey the DEPI specification option of mapping DEPI flows to a QAM Channel within an EQAM.")


class _DocsIfMCmtsDepiSessionConfigMethod_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionConfigMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("l2tpControl", 2))
    )


_DocsIfMCmtsDepiSessionConfigMethod_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionConfigMethod_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigMethod = _DocsIfMCmtsDepiSessionConfigMethod_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 8),
    _DocsIfMCmtsDepiSessionConfigMethod_Type()
)
docsIfMCmtsDepiSessionConfigMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigMethod.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigMethod.setDescription("Indicates the DEPI Tunnel mechanism used for the DEPI session. Currently only 'l2tpControl is supported. The value 'other' is used to indicate other means.")


class _DocsIfMCmtsDepiSessionConfigTSID_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigTSID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIfMCmtsDepiSessionConfigTSID_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigTSID_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigTSID = _DocsIfMCmtsDepiSessionConfigTSID_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 9),
    _DocsIfMCmtsDepiSessionConfigTSID_Type()
)
docsIfMCmtsDepiSessionConfigTSID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigTSID.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigTSID.setDescription("The TSID to be associated to the DEPI Session. TSID is a 16-bit unsigned integer value configured per QAM channel in the EQAM device and serves as a QAM channel identifier at several network levels. When this object is set to 0, at the most the L2TPv3 Control Plane of the DEPI session is established but not DEPI L2TPv3 Session itself. It means, there might be the situations where the DEPI Control Plane already exists e.g., a different DEPI session to same EQAM device. In this case the new entry will no trigger the DEPI Control Plane creation. The TSID value zero may accomplish functions like testing of DEPI Control Plane connectivity without launching the DEPI Session itself; DLM over a M-CMTS Core - EQAM devices path with no Active sessions for administrative purposes.")


class _DocsIfMCmtsDepiSessionConfigDEPIMode_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionConfigDEPIMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dmpt", 1),
          ("psp", 2))
    )


_DocsIfMCmtsDepiSessionConfigDEPIMode_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionConfigDEPIMode_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigDEPIMode = _DocsIfMCmtsDepiSessionConfigDEPIMode_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 10),
    _DocsIfMCmtsDepiSessionConfigDEPIMode_Type()
)
docsIfMCmtsDepiSessionConfigDEPIMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigDEPIMode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigDEPIMode.setDescription("The DEPI mode of operation of this entry 'dmpt' indicates DOCSIS MPT mode (D-MPT) 'psp' indicates Packet Streaming Protocol.")


class _DocsIfMCmtsDepiSessionConfigRsrcAllocReq_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigRsrcAllocReq based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsIfMCmtsDepiSessionConfigRsrcAllocReq_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigRsrcAllocReq_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigRsrcAllocReq = _DocsIfMCmtsDepiSessionConfigRsrcAllocReq_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 11),
    _DocsIfMCmtsDepiSessionConfigRsrcAllocReq_Type()
)
docsIfMCmtsDepiSessionConfigRsrcAllocReq.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigRsrcAllocReq.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigRsrcAllocReq.setDescription("A reference to docsIfMCmtsDepiRsrcAllocIndex of docsIfMCmtsDepiRsrcAllocTable used in the DEPI Session setup by the M-CMTS Core to configure EQAM PHBIDs. M-CMTS uses only the PHBIDs from the docsIfMCmtsDepiRsrcAllocTable for the DEPI resource allocation request, ignoring DEPI Flow ID values and UDP Ports. For the EQAM this object has no meaning as it is set to zero always.")
_DocsIfMCmtsDepiSessionConfigCinPhbIdPolicy_Type = SnmpTagValue
_DocsIfMCmtsDepiSessionConfigCinPhbIdPolicy_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigCinPhbIdPolicy = _DocsIfMCmtsDepiSessionConfigCinPhbIdPolicy_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 12),
    _DocsIfMCmtsDepiSessionConfigCinPhbIdPolicy_Type()
)
docsIfMCmtsDepiSessionConfigCinPhbIdPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigCinPhbIdPolicy.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigCinPhbIdPolicy.setDescription("A list of tags to reference CIN PHB policies in docsIfMCmtsDepiPhbPolicyTable for this DEPI session. This object is not meaningful for the EQAM, and reports a zero length octet string.")


class _DocsIfMCmtsDepiSessionConfigSyncEnabled_Type(TruthValue):
    """Custom type docsIfMCmtsDepiSessionConfigSyncEnabled based on TruthValue"""
    defaultValue = 2


_DocsIfMCmtsDepiSessionConfigSyncEnabled_Type.__name__ = "TruthValue"
_DocsIfMCmtsDepiSessionConfigSyncEnabled_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigSyncEnabled = _DocsIfMCmtsDepiSessionConfigSyncEnabled_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 13),
    _DocsIfMCmtsDepiSessionConfigSyncEnabled_Type()
)
docsIfMCmtsDepiSessionConfigSyncEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigSyncEnabled.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigSyncEnabled.setReference("DEPI Specification Section 6.5")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigSyncEnabled.setDescription("Indicates the DOCSIS Sync message handling at the Edge QAM based upon PSP or DMPT mode of operation. In MPT mode 'true' indicates the EQAM MUST perform Sync TimeStamp correction. In PSP mode 'true' indicates the EQAM MUST insert DOCSIS Sync messages.")


class _DocsIfMCmtsDepiSessionConfigSyncInterval_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigSyncInterval based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 1000),
    )


_DocsIfMCmtsDepiSessionConfigSyncInterval_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigSyncInterval_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigSyncInterval = _DocsIfMCmtsDepiSessionConfigSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 14),
    _DocsIfMCmtsDepiSessionConfigSyncInterval_Type()
)
docsIfMCmtsDepiSessionConfigSyncInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigSyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigSyncInterval.setUnits("docsisSyncSteps")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigSyncInterval.setDescription("Indicates the time nominal time interval for EQAM to insert DOCSIS Sync messages when operating in PSP mode. In DMPT mode this value is ignored. The unit reference of this object is steps of 200 usec. This object range covers the EQAM required support of DOCSIS Sync interval from 2 msec to 200 msec.")


class _DocsIfMCmtsDepiSessionConfigPhyParamsFlag_Type(Bits):
    """Custom type docsIfMCmtsDepiSessionConfigPhyParamsFlag based on Bits"""
    defaultHexValue = "00000000"

    namedValues = NamedValues(
        *(("frequency", 0),
          ("bandwidth", 1),
          ("power", 2),
          ("modulation", 3),
          ("interleaver", 4),
          ("j83Annex", 5),
          ("symbolRate", 6),
          ("mute", 7))
    )

_DocsIfMCmtsDepiSessionConfigPhyParamsFlag_Type.__name__ = "Bits"
_DocsIfMCmtsDepiSessionConfigPhyParamsFlag_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigPhyParamsFlag = _DocsIfMCmtsDepiSessionConfigPhyParamsFlag_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 15),
    _DocsIfMCmtsDepiSessionConfigPhyParamsFlag_Type()
)
docsIfMCmtsDepiSessionConfigPhyParamsFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigPhyParamsFlag.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigPhyParamsFlag.setDescription("When configuring an entry, DOCSIS PHY parameters may be set directly or default values are used to populate the entry. This object indicates which PHY parameter sets need to be sent by the M-CMTS Core in the DEPI session request. A BIT position set to '1' indicates the PHY parameter is set during the DEPI session establishment. In the EQAM indicates the PHY parameters set by the M-CMTS core during the DEPI Session establishment procedure.")


class _DocsIfMCmtsDepiSessionConfigChannelFrequency_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelFrequency based on Unsigned32"""
    defaultValue = 0


_DocsIfMCmtsDepiSessionConfigChannelFrequency_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigChannelFrequency_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelFrequency = _DocsIfMCmtsDepiSessionConfigChannelFrequency_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 16),
    _DocsIfMCmtsDepiSessionConfigChannelFrequency_Type()
)
docsIfMCmtsDepiSessionConfigChannelFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelFrequency.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelFrequency.setReference("DEPI specification")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelFrequency.setDescription("The channel frequency for the Downstream DEPI Session. A DEPI Session establishment success will update the corresponding ifIndex entry of docsIfChannelFrequency with this entry value if provided in entry creation, or the EQAM DEPI Frequency parameter advertised during the DEPI session negotiation.")


class _DocsIfMCmtsDepiSessionConfigChannelModulation_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelModulation based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("qam64", 3),
          ("qam256", 4))
    )


_DocsIfMCmtsDepiSessionConfigChannelModulation_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionConfigChannelModulation_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelModulation = _DocsIfMCmtsDepiSessionConfigChannelModulation_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 17),
    _DocsIfMCmtsDepiSessionConfigChannelModulation_Type()
)
docsIfMCmtsDepiSessionConfigChannelModulation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelModulation.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelModulation.setDescription("The channel modulation for the Downstream DEPI Session. A DEPI Session establishment success will update the corresponding ifIndex entry of docsIfDownChannelModulation with this entry value if provided in entry creation, or the EQAM DEPI Modulation parameter advertised during the DEPI session negotiation.")


class _DocsIfMCmtsDepiSessionConfigChannelInterleave_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelInterleave based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("taps8Increment16", 3),
          ("taps16Increment8", 4),
          ("taps32Increment4", 5),
          ("taps64Increment2", 6),
          ("taps128Increment1", 7),
          ("taps12increment17", 8),
          ("tabs128increment2", 9),
          ("tabs128increment3", 10),
          ("tabs128increment4", 11),
          ("tabs128increment5", 12),
          ("tabs128increment6", 13),
          ("tabs128increment7", 14),
          ("tabs128increment8", 15))
    )


_DocsIfMCmtsDepiSessionConfigChannelInterleave_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionConfigChannelInterleave_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelInterleave = _DocsIfMCmtsDepiSessionConfigChannelInterleave_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 18),
    _DocsIfMCmtsDepiSessionConfigChannelInterleave_Type()
)
docsIfMCmtsDepiSessionConfigChannelInterleave.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelInterleave.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelInterleave.setDescription("The channel Interleaver for the Downstream DEPI Session. A DEPI Session establishment success will update the corresponding ifIndex entry of docsIfDownChannelInterleave with this entry value if provided in entry creation, or the EQAM DEPI interleaver parameter advertised during the DEPI session negotiation.")


class _DocsIfMCmtsDepiSessionConfigChannelPower_Type(TenthdBmV):
    """Custom type docsIfMCmtsDepiSessionConfigChannelPower based on TenthdBmV"""
    defaultValue = 0


_DocsIfMCmtsDepiSessionConfigChannelPower_Type.__name__ = "TenthdBmV"
_DocsIfMCmtsDepiSessionConfigChannelPower_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelPower = _DocsIfMCmtsDepiSessionConfigChannelPower_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 19),
    _DocsIfMCmtsDepiSessionConfigChannelPower_Type()
)
docsIfMCmtsDepiSessionConfigChannelPower.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelPower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelPower.setDescription("The channel power level for the Downstream DEPI Session. A DEPI Session establishment success will update the corresponding ifIndex entry of docsIfDownChannelPower with this entry value if provided in entry creation, or the EQAM DEPI power level parameter advertised during the DEPI session negotiation.")


class _DocsIfMCmtsDepiSessionConfigChannelAnnex_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelAnnex based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("annexA", 3),
          ("annexB", 4),
          ("annexC", 5))
    )


_DocsIfMCmtsDepiSessionConfigChannelAnnex_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionConfigChannelAnnex_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelAnnex = _DocsIfMCmtsDepiSessionConfigChannelAnnex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 20),
    _DocsIfMCmtsDepiSessionConfigChannelAnnex_Type()
)
docsIfMCmtsDepiSessionConfigChannelAnnex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelAnnex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelAnnex.setDescription("The channel J.83 Annex type for the Downstream DEPI Session. A DEPI Session establishment success will update the corresponding ifIndex entry of docsIfDownChannelAnnex with this entry value if provided in entry creation, or the EQAM DEPI power level parameter advertised during the DEPI session negotiation. Also the value of docsIfDownChannelWidth is set according to the J.83 specification.")


class _DocsIfMCmtsDepiSessionConfigChannelSymbolRateM_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelSymbolRateM based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsIfMCmtsDepiSessionConfigChannelSymbolRateM_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigChannelSymbolRateM_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelSymbolRateM = _DocsIfMCmtsDepiSessionConfigChannelSymbolRateM_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 21),
    _DocsIfMCmtsDepiSessionConfigChannelSymbolRateM_Type()
)
docsIfMCmtsDepiSessionConfigChannelSymbolRateM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelSymbolRateM.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelSymbolRateM.setDescription("The value M for the estimation of the DS Symbol Rate as (10.24 MHz )*M/N")


class _DocsIfMCmtsDepiSessionConfigChannelSymbolRateN_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelSymbolRateN based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsIfMCmtsDepiSessionConfigChannelSymbolRateN_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigChannelSymbolRateN_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelSymbolRateN = _DocsIfMCmtsDepiSessionConfigChannelSymbolRateN_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 22),
    _DocsIfMCmtsDepiSessionConfigChannelSymbolRateN_Type()
)
docsIfMCmtsDepiSessionConfigChannelSymbolRateN.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelSymbolRateN.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelSymbolRateN.setDescription("The value N for the estimation of the DS Symbol Rate as (10.24 MHz )*M/N")


class _DocsIfMCmtsDepiSessionConfigChannelOutputRate_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionConfigChannelOutputRate based on Unsigned32"""
    defaultValue = 99

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_DocsIfMCmtsDepiSessionConfigChannelOutputRate_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionConfigChannelOutputRate_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelOutputRate = _DocsIfMCmtsDepiSessionConfigChannelOutputRate_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 23),
    _DocsIfMCmtsDepiSessionConfigChannelOutputRate_Type()
)
docsIfMCmtsDepiSessionConfigChannelOutputRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelOutputRate.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelOutputRate.setReference("DEPI M-CMTS Core Output Rate")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelOutputRate.setDescription("The percentage of the maximum output rate for the aggregated traffic that is being sent though this M-CMTS Downstream interface to the QAM channel associated with this DEPI session. Using a value lower than 100% of the QAM channel configured payload rate prevents the build up of a queue delay when MPEG-TS nulls are added in the presence of jitter in the CIN. This object is meaningful only to the M-CMTS core. The EQAM device reports a value 0.")
_DocsIfMCmtsDepiSessionConfigChannelBurstSize_Type = Unsigned32
_DocsIfMCmtsDepiSessionConfigChannelBurstSize_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelBurstSize = _DocsIfMCmtsDepiSessionConfigChannelBurstSize_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 24),
    _DocsIfMCmtsDepiSessionConfigChannelBurstSize_Type()
)
docsIfMCmtsDepiSessionConfigChannelBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelBurstSize.setDescription("The maximum burst size for the aggregate output rate of this M-CMTS Downstream Interface. The default value of this object corresponds to 3 M-CMTS Core payload MTUs. This value has no meaning for the EQAM device and reports a value of 0.")
_DocsIfMCmtsDepiSessionConfigStorage_Type = StorageType
_DocsIfMCmtsDepiSessionConfigStorage_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigStorage = _DocsIfMCmtsDepiSessionConfigStorage_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 25),
    _DocsIfMCmtsDepiSessionConfigStorage_Type()
)
docsIfMCmtsDepiSessionConfigStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigStorage.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigStorage.setDescription("The storage realization of the entry. No columnar values can be changed if the StorageType of an entry is 'permanent'.")
_DocsIfMCmtsDepiSessionConfigRowStatus_Type = RowStatus
_DocsIfMCmtsDepiSessionConfigRowStatus_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigRowStatus = _DocsIfMCmtsDepiSessionConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 26),
    _DocsIfMCmtsDepiSessionConfigRowStatus_Type()
)
docsIfMCmtsDepiSessionConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigRowStatus.setDescription("The status of this conceptual table row entry. In order to set an entry to the 'active' status, the MIB objects below must be set to proper values: Other objects default values are used for the DEPI session docsIfMCmtsDepiSessionConfigCableMacIfIndex docsIfMCmtsDepiSessionConfigRemoteAddr docsIfMCmtsDepiSessionConfigTSID docsIfMCmtsDepiSessionConfigDEPIMode docsIfMCmtsDepiSessionConfigRsrcAllocReq docsIfMCmtsDepiSessionConfigMethod docsIfMCmtsDepiSessionConfigPhyFlag docsIfMCmtsDepiSessionConfigChannelId must be unique within the MAC sublayer domain in order to set this entry to active, PHY parameters listed below are not required to be populated in this table, then default values are used to populate the entry or implementation may opt to not instantiate those objects. docsIfMCmtsDepiSessionConfigChannelFrequency docsIfMCmtsDepiSessionConfigChannelModulation docsIfMCmtsDepiSessionConfigChannelInterleave docsIfMCmtsDepiSessionConfigChannelPower docsIfMCmtsDepiSessionConfigChannelAnnex docsIfMCmtsDepiSessionConfigSyncInterval When the row entry is 'active' the DEPI tunnel control and/or the DEPI session is established. Retries and timeouts are proper of the DEPI Tunnel protocol used. For L2TPv3 while the entry is active the M-CMTS must continue to set the DEPI session and log the respective errors for unsuccessful operations. Relationship with the IfTable ifAdminStatus Setting ifAdminStatus from ifTable to the interface pointed by this entry (docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex) to 'down' sets this entry Row Status to 'notInService'. A set to ifAdminStatus to 'up' while in 'down' state sets back the Row Status to 'active'. The opposite is not true: a set to this object to 'active' when previously 'notInService' and while ifAdmiStatus is 'down' returns an error 'inconsistentValue', such only one point of contact is needed to enable and disable the interface. Setting this object to 'notInService' while ifAdminStatus is 'down' sets ifOperStatus to 'down'. Setting this entry to 'notInService' will tear down the DEPI session. DEPI Tunnel Control teardown in the absence of sessions is Tunnel protocol dependent, e.g., for L2TPv3 Control Connections may use tunnel Idle Timeout objects defined in L2TP-MIB. Due to the dependencies of IfAdminStatus and this table row Status, M-CMTS Core and EQAM devices MUST not age out entries with Row Status 'notInService' and docsIfMCmtsDepiSessionInfoState in 'ifAdmiStatusSetToDown'.")
_DocsIfMCmtsDepiSessionConfigChannelId_Type = Unsigned32
_DocsIfMCmtsDepiSessionConfigChannelId_Object = MibTableColumn
docsIfMCmtsDepiSessionConfigChannelId = _DocsIfMCmtsDepiSessionConfigChannelId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 1, 1, 27),
    _DocsIfMCmtsDepiSessionConfigChannelId_Type()
)
docsIfMCmtsDepiSessionConfigChannelId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionConfigChannelId.setDescription("The downstream channel identification of this M-CMTS Downstream interface. During entry creation The M-CMTS Core assigns a Channel ID if this object is not provided. When this object is set to a Channel ID value already in use by a different downstream interface within the same MAC domain the error 'inconsistentValue' error is returned if this entry is active.")
_DocsIfMCmtsDepiSessionInfoTable_Object = MibTable
docsIfMCmtsDepiSessionInfoTable = _DocsIfMCmtsDepiSessionInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2)
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoTable.setDescription("This table provides M-CMTS Downstream Interface with DEPI session information related to the DEPI session configuration process.")
_DocsIfMCmtsDepiSessionInfoEntry_Object = MibTableRow
docsIfMCmtsDepiSessionInfoEntry = _DocsIfMCmtsDepiSessionInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1)
)
docsIfMCmtsDepiSessionInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoEntry.setDescription("A conceptual row for this table. Entries in this table are created when a DEPI Session Configuration Table entry becomes active. Both entries are linked through docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex, which is equivalent to ifIndex from other M-CMTS Downstream interface tables.")


class _DocsIfMCmtsDepiSessionInfoCfgIndex_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionInfoCfgIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionInfoCfgIndex_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionInfoCfgIndex_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoCfgIndex = _DocsIfMCmtsDepiSessionInfoCfgIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 1),
    _DocsIfMCmtsDepiSessionInfoCfgIndex_Type()
)
docsIfMCmtsDepiSessionInfoCfgIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoCfgIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoCfgIndex.setDescription("The value of the docsIfMCmtsDepiSessionConfigTable index (docsIfMCmtsDepiSessionConfigIndex) associated to this M-CMTS Downstream Interface Entry.")
_DocsIfMCmtsDepiSessionInfoUdpPort_Type = InetPortNumber
_DocsIfMCmtsDepiSessionInfoUdpPort_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoUdpPort = _DocsIfMCmtsDepiSessionInfoUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 2),
    _DocsIfMCmtsDepiSessionInfoUdpPort_Type()
)
docsIfMCmtsDepiSessionInfoUdpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoUdpPort.setDescription("The UDP Port reported by the EQAM when the DEPI session uses the L2TPv3 Header Over UDP. This object reports a value 0 when the DEPI session is running with the L2TPv3 Session IP Header. This port number is negotiated between the M-CMTS Core and the EQAM according to the L2TPv3 RFC.")


class _DocsIfMCmtsDepiSessionInfoMaxPayload_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionInfoMaxPayload based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionInfoMaxPayload_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionInfoMaxPayload_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoMaxPayload = _DocsIfMCmtsDepiSessionInfoMaxPayload_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 3),
    _DocsIfMCmtsDepiSessionInfoMaxPayload_Type()
)
docsIfMCmtsDepiSessionInfoMaxPayload.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoMaxPayload.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoMaxPayload.setReference("DEPI specification, Signaling DEPI specification Annex A")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoMaxPayload.setDescription("The maximum MTU negotiated between the M-CMTS Core and the EQAM during the DEPI session establishment process. The local payload MTU is known from the IfEntry of this M-CMTS Downstream Interface. It considers the header subtractions as indicated in the DEPI specification.")


class _DocsIfMCmtsDepiSessionInfoPathPayload_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionInfoPathPayload based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionInfoPathPayload_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionInfoPathPayload_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoPathPayload = _DocsIfMCmtsDepiSessionInfoPathPayload_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 4),
    _DocsIfMCmtsDepiSessionInfoPathPayload_Type()
)
docsIfMCmtsDepiSessionInfoPathPayload.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoPathPayload.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoPathPayload.setReference("DEPI specification, Network MTU")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoPathPayload.setDescription("The maximum MTU traversing the CIN from M-CMTS Core to the EQAM. This calculated by the M-CMTS core by procedures such MTU discovery as described in the DEPI specification.")


class _DocsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs_Type(TruthValue):
    """Custom type docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs based on TruthValue"""
    defaultValue = 2


_DocsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs_Type.__name__ = "TruthValue"
_DocsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs = _DocsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 5),
    _DocsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs_Type()
)
docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs.setDescription("Reports if the M-CMTS includes DOCSIS MAP messages and other MAC Management messages in the Downstream interface entry associated with this DEPI control entry. The CMTS determines weather the M-CMTS Donwstream Interface includes DOCSIS messages as part of the DEPI payload.")


class _DocsIfMCmtsDepiSessionInfoRsrcAllocResp_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionInfoRsrcAllocResp based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsIfMCmtsDepiSessionInfoRsrcAllocResp_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionInfoRsrcAllocResp_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoRsrcAllocResp = _DocsIfMCmtsDepiSessionInfoRsrcAllocResp_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 6),
    _DocsIfMCmtsDepiSessionInfoRsrcAllocResp_Type()
)
docsIfMCmtsDepiSessionInfoRsrcAllocResp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoRsrcAllocResp.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoRsrcAllocResp.setDescription("In the M-CMTS core a reference to docsIfMCmtsDepiRsrcAllocIndex of docsIfMCmtsDepiRsrcAllocTable as reported by the EQAM during the DEPI session establishment process. The number of PHBIDs in the entries referenced in docsIfMCmtsDepiSessionConfigRsrcAllocReq and this object may differ if the EQAM Host IP signals a partial list of PBHIDs during the DEPI session establishment. In the EQAM a value 0 indicates no reference to docsIfMCmtsDepiRsrcAllocTable. A non-zero value indicates the value of docsIfMCmtsDepiRsrcAllocIndex in docsIfMCmtsDepiRsrcAllocTable as being signaled by the EQAM to the M-CMTS Core.")
_DocsIfMCmtsDepiSessionInfoConnCtrlID_Type = Unsigned32
_DocsIfMCmtsDepiSessionInfoConnCtrlID_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoConnCtrlID = _DocsIfMCmtsDepiSessionInfoConnCtrlID_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 7),
    _DocsIfMCmtsDepiSessionInfoConnCtrlID_Type()
)
docsIfMCmtsDepiSessionInfoConnCtrlID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoConnCtrlID.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoConnCtrlID.setDescription("Indicates the DEPI Tunnel Connection Control Identifier For L2TPv3 this corresponds to CCID.")
_DocsIfMCmtsDepiSessionInfoEQAMSessionID_Type = Unsigned32
_DocsIfMCmtsDepiSessionInfoEQAMSessionID_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoEQAMSessionID = _DocsIfMCmtsDepiSessionInfoEQAMSessionID_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 8),
    _DocsIfMCmtsDepiSessionInfoEQAMSessionID_Type()
)
docsIfMCmtsDepiSessionInfoEQAMSessionID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoEQAMSessionID.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoEQAMSessionID.setDescription("Indicates the DEPI Session Identifier associated to the EQAM IP host. In the M-CMTS it corresponds to the L2TPv3 Remote Session ID, while in the EQAM indicates the local Session ID. This object in conjunction with the Connection Control ID identifies the DEPI session.")


class _DocsIfMCmtsDepiSessionInfoOwner_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionInfoOwner based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("management", 1),
          ("dynamic", 2))
    )


_DocsIfMCmtsDepiSessionInfoOwner_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionInfoOwner_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoOwner = _DocsIfMCmtsDepiSessionInfoOwner_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 9),
    _DocsIfMCmtsDepiSessionInfoOwner_Type()
)
docsIfMCmtsDepiSessionInfoOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoOwner.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoOwner.setDescription("The creation method of the entry. Applicable to both M-CMTS Core and EQAM devices. 'management' Indicates the entry was created via a direct configuration management such as SNMP or command line. 'dynamic' Indicates the entry was created via a mechanism different of user management, e.g., auto discovery or dynamic addition with the assistance of other Interfaces like ERMI. Writable columnar values of entries with this object set to 'dynamic' should not be changed via management operations. An attempt to do so returns an SNMP error 'notWritable'.")


class _DocsIfMCmtsDepiSessionInfoState_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionInfoState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("depiSessionUp", 2),
          ("depiSessionError", 3))
    )


_DocsIfMCmtsDepiSessionInfoState_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionInfoState_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoState = _DocsIfMCmtsDepiSessionInfoState_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 10),
    _DocsIfMCmtsDepiSessionInfoState_Type()
)
docsIfMCmtsDepiSessionInfoState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoState.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoState.setDescription("A high level state of the DEPI session. 'depiSessionUp' Indicates the DEPI session is UP and able to pass traffic. 'depiSessionError' Indicates the DEPI session encountered an error and the DEPI session was disconnected or never reached the session connection state. docsIfMCmtsDepiSessionInfoErrorCode indicates possible reasons for the error conditions.")


class _DocsIfMCmtsDepiSessionInfoErrorCode_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionInfoErrorCode based on Integer32"""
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
        *(("none", 1),
          ("invalidMACInterfaceValue", 2),
          ("invalidDSInterfaceValue", 3),
          ("noResourcesForDSInterfaceIndex", 4),
          ("l2tpv3Error", 5),
          ("ifAdminStatusSetToDown", 6))
    )


_DocsIfMCmtsDepiSessionInfoErrorCode_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionInfoErrorCode_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoErrorCode = _DocsIfMCmtsDepiSessionInfoErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 11),
    _DocsIfMCmtsDepiSessionInfoErrorCode_Type()
)
docsIfMCmtsDepiSessionInfoErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoErrorCode.setDescription("The error Code raised when docsIfMCmtsDepiSessionInfoState is 'depiSessionError' 'invalidMACInterfaceValue' Indicates wrong assignment of the M-CMTS MAC interface ifIndex. 'invalidDSInterfaceValue' Indicates wrong assignment of the M-CMTS Downstream interface ifIndex 'noResourcesForDSInterfaceIfIndex' Indicates the M-CMTS Core has no more resources to assign a session to this entry. 'l2tpv3Error' An L2TPv3 StopCCN or CDN message was issued 'ifAdminStatusSetToDown' Indicates the ifAdminStatus was set to down and the session was torn down. More details are in the Row Status and ifAdminStatus relationship, described in docsIfMCmtsDepiSessionConfigRowStatus. More detail state may be provided by the proper DEPI tunnel Mechanism, e.g., L2TP-MIB l2tpTunnelStatsEntry.")
_DocsIfMCmtsDepiSessionInfoCreationTime_Type = TimeStamp
_DocsIfMCmtsDepiSessionInfoCreationTime_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoCreationTime = _DocsIfMCmtsDepiSessionInfoCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 12),
    _DocsIfMCmtsDepiSessionInfoCreationTime_Type()
)
docsIfMCmtsDepiSessionInfoCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoCreationTime.setDescription("The sysUptime when the entry was turned active.")
_DocsIfMCmtsDepiSessionInfoStorage_Type = StorageType
_DocsIfMCmtsDepiSessionInfoStorage_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoStorage = _DocsIfMCmtsDepiSessionInfoStorage_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 2, 1, 13),
    _DocsIfMCmtsDepiSessionInfoStorage_Type()
)
docsIfMCmtsDepiSessionInfoStorage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoStorage.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoStorage.setDescription("The storage realization of the entry. This object value is the same as the corresponding entry of docsIfMCmtsDepiSessionInfoStorage.")
_DocsIfMCmtsDepiRsrcAllocTable_Object = MibTable
docsIfMCmtsDepiRsrcAllocTable = _DocsIfMCmtsDepiRsrcAllocTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3)
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocTable.setDescription("A table containing PHBIDs Resources used for DEPI applications. At the M-CMTS core these entries contain information about the mapping of egress traffic to PHIDs and DEPI flow IDs also known as DEPI payload encapsulation. For the M-CMTS Core there are two type of entries: o One set of entries is a preconfigured list of PHBIDs used for M-CMTS requests to EQAM IP Host, e.g., the MIB object docsIfMCmtsDepiSessionConfigRsrcAllocReq references those type of entry sets. In those entries the values of docsIfMCmtsDepiRsrcAllocUdpPort, docsIfMCmtsDepiRsrcAllocFlowId and docsIfMCmtsDepiRsrcAllocPolicyScnTags are ignored by the M-CMTS. o The second set of entries has the responses from the EQAM IP host to the M-CMTS when the DEPI session request is successful. The object docsIfMCmtsDepiSessionConfigPhbIdResp in docsIfMCmtsDepiSessionConfigTable references an entry of this type. The EQAM MAY implement this table to configure the different queue prioritization of the DEPI flow IDs, PHBIDs and UDP ports triplet used in the DEPI Resource allocation response to the M-CMTS. If this table is not implemented by the EQAM device the object docsIfMCmtsDepiSessionInfoRsrcAllocResp is set to zero, and the DEPI session Resource Allocation response is vendor specific. Also the EQAM device MAY implement this table as read-only for the purpose of debugging the DEPI Resource Allocation Responses sent to the M-CMTS core.")
_DocsIfMCmtsDepiRsrcAllocEntry_Object = MibTableRow
docsIfMCmtsDepiRsrcAllocEntry = _DocsIfMCmtsDepiRsrcAllocEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1)
)
docsIfMCmtsDepiRsrcAllocEntry.setIndexNames(
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocIndex"),
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocSeq"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocEntry.setDescription("A conceptual row for this table. At minimum two entries for docsIfMCmtsDepiRsrcAllocSeq (two Flow ID entries) per docsIfMCmtsDepiRsrcAllocIndex value are needed for DEPI PSP mode. When the docsIfMCmtsDepiRsrcAllocIndex is used for DMPT mode one flow Id entry value is required. The PHBIDs contained in this entry are expanded with the tags of docsIfMCmtsDepiRsrcAllocPolicySCNTags to indicate the association of PSP packets attributes such as DOCSIS MAPS, DOCSIS MAC messages and DOCSIS Service Flows to a DEPI Flow ID. Thus, the EQAM IP Host uses those DEPI flow IDs to prioritize the QAM channel traffic.")


class _DocsIfMCmtsDepiRsrcAllocIndex_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiRsrcAllocIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiRsrcAllocIndex_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiRsrcAllocIndex_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocIndex = _DocsIfMCmtsDepiRsrcAllocIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 1),
    _DocsIfMCmtsDepiRsrcAllocIndex_Type()
)
docsIfMCmtsDepiRsrcAllocIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocIndex.setDescription("The first index of this table. Multiple DEPI Flow Ids are within a docsIfMCmtsDepiRsrcAllocIndex value.")


class _DocsIfMCmtsDepiRsrcAllocSeq_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiRsrcAllocSeq based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiRsrcAllocSeq_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiRsrcAllocSeq_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocSeq = _DocsIfMCmtsDepiRsrcAllocSeq_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 2),
    _DocsIfMCmtsDepiRsrcAllocSeq_Type()
)
docsIfMCmtsDepiRsrcAllocSeq.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocSeq.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocSeq.setDescription("The sequence index for entries within the same docsIfMCmtsDepiRsrcAllocIndex value. EQAM IP Host may reply with less PHBIDs than requested, then, the M-CMTS Core skips the sequence index of missing PHBIDs when creating the Resource Allocation entry response. As a rule of thumb this object has the minimal queuing priority information for DEPI flows treatment in the EQAM. The lowest sequence value indicates the DEPI Flow ID with the highest priority treatment at the EQAM (e.g., DOCSIS MAC messages should be allocated to that flow) and the highest sequence number indicates the DEPI Flow ID with the lowest priority.")


class _DocsIfMCmtsDepiRsrcAllocPhbId_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiRsrcAllocPhbId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_DocsIfMCmtsDepiRsrcAllocPhbId_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiRsrcAllocPhbId_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocPhbId = _DocsIfMCmtsDepiRsrcAllocPhbId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 3),
    _DocsIfMCmtsDepiRsrcAllocPhbId_Type()
)
docsIfMCmtsDepiRsrcAllocPhbId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocPhbId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocPhbId.setDescription("The PHB identifier (per-Hub-Behavior ID) associated to this entry. In PSP a minimum of two PHBIDs for two flow IDs corresponds to PHBIDs EF and BE. BE is the PHBID for the one Flow ID PHBID required in DMPT mode.")


class _DocsIfMCmtsDepiRsrcAllocFlowId_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiRsrcAllocFlowId based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiRsrcAllocFlowId_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiRsrcAllocFlowId_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocFlowId = _DocsIfMCmtsDepiRsrcAllocFlowId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 4),
    _DocsIfMCmtsDepiRsrcAllocFlowId_Type()
)
docsIfMCmtsDepiRsrcAllocFlowId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocFlowId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocFlowId.setDescription("The Flow ID value reported in the Resource Allocation Response for the corresponding PHBID.")


class _DocsIfMCmtsDepiRsrcAllocUdpPort_Type(InetPortNumber):
    """Custom type docsIfMCmtsDepiRsrcAllocUdpPort based on InetPortNumber"""
    defaultValue = 0


_DocsIfMCmtsDepiRsrcAllocUdpPort_Type.__name__ = "InetPortNumber"
_DocsIfMCmtsDepiRsrcAllocUdpPort_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocUdpPort = _DocsIfMCmtsDepiRsrcAllocUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 5),
    _DocsIfMCmtsDepiRsrcAllocUdpPort_Type()
)
docsIfMCmtsDepiRsrcAllocUdpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocUdpPort.setDescription("The UDP Port reported by the Resource Allocation Response for the corresponding PHBID in this table.")


class _DocsIfMCmtsDepiRsrcAllocPolicyScnTags_Type(SnmpTagValue):
    """Custom type docsIfMCmtsDepiRsrcAllocPolicyScnTags based on SnmpTagValue"""
    defaultValue = OctetString("")


_DocsIfMCmtsDepiRsrcAllocPolicyScnTags_Type.__name__ = "SnmpTagValue"
_DocsIfMCmtsDepiRsrcAllocPolicyScnTags_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocPolicyScnTags = _DocsIfMCmtsDepiRsrcAllocPolicyScnTags_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 6),
    _DocsIfMCmtsDepiRsrcAllocPolicyScnTags_Type()
)
docsIfMCmtsDepiRsrcAllocPolicyScnTags.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocPolicyScnTags.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocPolicyScnTags.setDescription("A list of Service Class Names (SCN) tags associated to PHBID/Flow IDs. The policies associated to each DEPI Flow ID of this table allow the mapping of specific DOCSIS Service Flows well distinguished by SCN. The SCN encoding does not include the null terminated octets as DOCSIS specify for other configuration mechanisms such as Cable Modem config files encoding. This object is applicable to M-CMTS core but not to EQAM devices. In D-MPT mode no tags are needed since all DOCSIS traffic is mapped to same DEPI Flow ID, thus this object is set to zero-length string (no tag) or ignored. In PSP mode DOCSIS MAPS, DOCSIS MAC messages and PacketCable 1.0/1.5 voice traffic are mapped to the highest priority DEPI Flow ID (lower sequence number in the Resource allocation response) If this object is empty (no tag), the default policy is used. In PSP mode the default policy consists to assign the DEPI Flow ID of the lowest priority (highest sequence number) to the DOCSIS traffic. DOCSIS Traffic not matched to a policy Tag is mapped to the default policy Flow ID. In PSP mode the docsIfMCmtsDepiRsrcAllocSeq values pointed in a M-CMTS Core Resource Allocation Request has the preconfigured Policy Tags to map DOCSIS traffic to DEPI Flow IDs. When the Resource Allocation response from the EQAM is received, it could have same or less of the PHBIDs requested, and the PHBID references could be in a different order sequence. Therefore, the M-CMTS Core MUST accommodate the policy Tags initial configuration to the EQAM order sequence and number of PHBIDs. For example: A Resource Allocation Request: Seq Num PHBID Flow ID UDP Port Policy Tags -------- ------ -------- --------- ------------ 1 EF VoiceGold* 2 AF VideoConference 3 BE empty - no tag - * - PCMM voice service based on SCN, no PacketCable 1.0/1.5 voice The EQAM Resource Allocation response: Seq Num PHBID Flow ID UDP Port Policy Tags -------- ------ -------- --------- ------------ 1 EF 6 50201 2 BE 7 50202 It is vendor specific to re-allocate the policy Tags in the case of less DEPI Flow IDs in the Resource Allocation response than in the requests. In the example PHBID AF policy tag could be assigned to either Flow ID 6 or 7 Final Resource Allocation Tag reordering Seq Num PHBID Flow ID UDP Port Policy Tags -------- ------ -------- --------- ------------ 1 EF 6 50201 VoiceGold VideoConference 2 BE 7 50202 empty - no tag - Change of sequence in the response example: A Resource Allocation Request: Seq Num PHBID Flow ID UDP Port Policy Tags -------- ------ -------- --------- ------------ 1 0x30 VoiceGold 2 0x20 VideoConference 3 0x10 empty - no tag - * - PCMM voice service based on SCN, no PacketCable 1.0/1.5 voice The EQAM Resource Allocation response: Seq Num PHBID Flow ID UDP Port Policy Tags -------- ------ -------- --------- ------------ 1 0x20 6 50201 2 0x10 7 50202 3 0x30 8 50203 Final Resource Allocation Tag reordering Seq Num PHBID Flow ID UDP Port Policy Tags -------- ------ -------- --------- ------------ 1 0x20 6 50201 VoiceGold 2 0x10 7 50202 VideoConference 3 0x30 8 50203 empty - no tag -")


class _DocsIfMCmtsDepiRsrcAllocStorage_Type(StorageType):
    """Custom type docsIfMCmtsDepiRsrcAllocStorage based on StorageType"""
    defaultValue = 2


_DocsIfMCmtsDepiRsrcAllocStorage_Type.__name__ = "StorageType"
_DocsIfMCmtsDepiRsrcAllocStorage_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocStorage = _DocsIfMCmtsDepiRsrcAllocStorage_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 7),
    _DocsIfMCmtsDepiRsrcAllocStorage_Type()
)
docsIfMCmtsDepiRsrcAllocStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocStorage.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocStorage.setDescription("The storage realization of this entry. Entries corresponding to a Resource Allocation Response are of type 'volatile' and do not persist. Entries set as 'permanent' need not write access for its read-create type base objects. All entries within the same docsIfMCmtsDepiRsrcAllocIndex share the same StorageType value.")
_DocsIfMCmtsDepiRsrcAllocRowStatus_Type = RowStatus
_DocsIfMCmtsDepiRsrcAllocRowStatus_Object = MibTableColumn
docsIfMCmtsDepiRsrcAllocRowStatus = _DocsIfMCmtsDepiRsrcAllocRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 3, 1, 8),
    _DocsIfMCmtsDepiRsrcAllocRowStatus_Type()
)
docsIfMCmtsDepiRsrcAllocRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiRsrcAllocRowStatus.setDescription("The status of this conceptual row. Administratively created entries need only set the value of docsIfMCmtsDepiRsrcAllocPhbId to become 'active'. All other read-create columnar objects are not instantiated or set to default values if not set during row creation.")
_DocsIfMCmtsDepiSessionStatsTable_Object = MibTable
docsIfMCmtsDepiSessionStatsTable = _DocsIfMCmtsDepiSessionStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 4)
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionStatsTable.setDescription("This table provides DEPI Session statistics for the M-CMTS Downstream Interface.")
_DocsIfMCmtsDepiSessionStatsEntry_Object = MibTableRow
docsIfMCmtsDepiSessionStatsEntry = _DocsIfMCmtsDepiSessionStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 4, 1)
)
docsIfMCmtsDepiSessionStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionStatsEntry.setDescription("A conceptual row for this table.")
_DocsIfMCmtsDepiSessionInfoOutOfSequencePkts_Type = Counter32
_DocsIfMCmtsDepiSessionInfoOutOfSequencePkts_Object = MibTableColumn
docsIfMCmtsDepiSessionInfoOutOfSequencePkts = _DocsIfMCmtsDepiSessionInfoOutOfSequencePkts_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 4, 1, 1),
    _DocsIfMCmtsDepiSessionInfoOutOfSequencePkts_Type()
)
docsIfMCmtsDepiSessionInfoOutOfSequencePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoOutOfSequencePkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionInfoOutOfSequencePkts.setDescription("The count of DEPI session packets out of sequence. It is vendor dependent the re-sequence of DEPI packets. EQAM Implementations that do not re-sequence DEPI packets also increase the value of ifInDiscards for the respective entry. This counter is meaningful for M-CMTS Downstream interfaces configured in PSP mode. This object is not instantiated for D-MPT mode of operation.")
_DocsIfMCmtsDepiSessionCinLatency_ObjectIdentity = ObjectIdentity
docsIfMCmtsDepiSessionCinLatency = _DocsIfMCmtsDepiSessionCinLatency_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5)
)


class _DocsIfMCmtsDepiSessionCinLatencyInterval_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionCinLatencyInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 420),
    )


_DocsIfMCmtsDepiSessionCinLatencyInterval_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionCinLatencyInterval_Object = MibScalar
docsIfMCmtsDepiSessionCinLatencyInterval = _DocsIfMCmtsDepiSessionCinLatencyInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5, 1),
    _DocsIfMCmtsDepiSessionCinLatencyInterval_Type()
)
docsIfMCmtsDepiSessionCinLatencyInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyInterval.setDescription("The time interval used to measure periodically the CIN latency per DEPI session. Active measurement of CIN latency applies to active DEPI sessions only. This object is constrained to 420 seconds to prevent the Master Clock counter overruns. A value zero indicates no CIN latency measurements to be performed.")


class _DocsIfMCmtsDepiSessionCinLatencyThrshld_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionCinLatencyThrshld based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionCinLatencyThrshld_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionCinLatencyThrshld_Object = MibScalar
docsIfMCmtsDepiSessionCinLatencyThrshld = _DocsIfMCmtsDepiSessionCinLatencyThrshld_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5, 2),
    _DocsIfMCmtsDepiSessionCinLatencyThrshld_Type()
)
docsIfMCmtsDepiSessionCinLatencyThrshld.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyThrshld.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyThrshld.setUnits("MasterClockTicks")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyThrshld.setDescription("The CIN latency threshold measured in DOCSIS Master clock ticks to be reported as an event when exceeded. The DOCSIS Master Clock is the 10.24 MHz reference clock.")


class _DocsIfMCmtsDepiSessionCinEventLevel_Type(Integer32):
    """Custom type docsIfMCmtsDepiSessionCinEventLevel based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("emergency", 1),
          ("alert", 2),
          ("critical", 3),
          ("error", 4),
          ("warning", 5),
          ("notice", 6),
          ("information", 7),
          ("debug", 8))
    )


_DocsIfMCmtsDepiSessionCinEventLevel_Type.__name__ = "Integer32"
_DocsIfMCmtsDepiSessionCinEventLevel_Object = MibScalar
docsIfMCmtsDepiSessionCinEventLevel = _DocsIfMCmtsDepiSessionCinEventLevel_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5, 3),
    _DocsIfMCmtsDepiSessionCinEventLevel_Type()
)
docsIfMCmtsDepiSessionCinEventLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinEventLevel.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinEventLevel.setDescription("The desired event level to report in case of the CIN latency threshold being exceeded.")


class _DocsIfMCmtsDepiSessionCinLastValue_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionCinLastValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionCinLastValue_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionCinLastValue_Object = MibScalar
docsIfMCmtsDepiSessionCinLastValue = _DocsIfMCmtsDepiSessionCinLastValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5, 4),
    _DocsIfMCmtsDepiSessionCinLastValue_Type()
)
docsIfMCmtsDepiSessionCinLastValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLastValue.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLastValue.setUnits("MasterClockTicks")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLastValue.setDescription("The CIN latency value measured for the DEPI session pointed by docsIfMCmtsDepiSessionCinLastValueIfIndex.")
_DocsIfMCmtsDepiSessionCinLastValueIfIndex_Type = InterfaceIndex
_DocsIfMCmtsDepiSessionCinLastValueIfIndex_Object = MibScalar
docsIfMCmtsDepiSessionCinLastValueIfIndex = _DocsIfMCmtsDepiSessionCinLastValueIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5, 5),
    _DocsIfMCmtsDepiSessionCinLastValueIfIndex_Type()
)
docsIfMCmtsDepiSessionCinLastValueIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLastValueIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLastValueIfIndex.setDescription("The ifIndex of the DEPI Session associated to the CIN latency value pointed measured for the DEPI session pointed by docsIfMCmtsDepiSessionCinLastValue.")
_DocsIfMCmtsDepiSessionCinLatencyValueLastTime_Type = TimeTicks
_DocsIfMCmtsDepiSessionCinLatencyValueLastTime_Object = MibScalar
docsIfMCmtsDepiSessionCinLatencyValueLastTime = _DocsIfMCmtsDepiSessionCinLatencyValueLastTime_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 5, 6),
    _DocsIfMCmtsDepiSessionCinLatencyValueLastTime_Type()
)
docsIfMCmtsDepiSessionCinLatencyValueLastTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyValueLastTime.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyValueLastTime.setDescription("The sysUpTime value of the last time the object docsIfMCmtsDepiSessionCinLastValue was updated.")
_DocsIfMCmtsDepiSessionCinLatencyPerfTable_Object = MibTable
docsIfMCmtsDepiSessionCinLatencyPerfTable = _DocsIfMCmtsDepiSessionCinLatencyPerfTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 6)
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfTable.setDescription("This table provides accumulative measurements of the CIN latency on the network.")
_DocsIfMCmtsDepiSessionCinLatencyPerfEntry_Object = MibTableRow
docsIfMCmtsDepiSessionCinLatencyPerfEntry = _DocsIfMCmtsDepiSessionCinLatencyPerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 6, 1)
)
docsIfMCmtsDepiSessionCinLatencyPerfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfEntry.setDescription("A conceptual row for this table. It is a vendor implementation to limit the number of entries per DEPI session (ifIndex) to be stored in this table. When the table is full, the oldest measurement is replaced with a new one.")
_DocsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq_Type = Unsigned32
_DocsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq_Object = MibTableColumn
docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq = _DocsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 6, 1, 1),
    _DocsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq_Type()
)
docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq.setDescription("The interval sequence where the CIN latency measurement was taken. It is valid an implementation that overrides the oldest sequence number entry with the most recent measurement.")


class _DocsIfMCmtsDepiSessionCinLatencyPerfValue_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiSessionCinLatencyPerfValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIfMCmtsDepiSessionCinLatencyPerfValue_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiSessionCinLatencyPerfValue_Object = MibTableColumn
docsIfMCmtsDepiSessionCinLatencyPerfValue = _DocsIfMCmtsDepiSessionCinLatencyPerfValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 6, 1, 2),
    _DocsIfMCmtsDepiSessionCinLatencyPerfValue_Type()
)
docsIfMCmtsDepiSessionCinLatencyPerfValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfValue.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfValue.setUnits("MasterClockTicks")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyPerfValue.setDescription("The CIN latency value measured for the DEPI session pointed by this entry.")
_DocsIfMCmtsDepiSessionCinLatencyTime_Type = TimeTicks
_DocsIfMCmtsDepiSessionCinLatencyTime_Object = MibTableColumn
docsIfMCmtsDepiSessionCinLatencyTime = _DocsIfMCmtsDepiSessionCinLatencyTime_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 1, 6, 1, 3),
    _DocsIfMCmtsDepiSessionCinLatencyTime_Type()
)
docsIfMCmtsDepiSessionCinLatencyTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyTime.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiSessionCinLatencyTime.setDescription("The sysUpTime value of the last time this entry was updated.")
_DocsIfMCmtsDepiQosObjects_ObjectIdentity = ObjectIdentity
docsIfMCmtsDepiQosObjects = _DocsIfMCmtsDepiQosObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2)
)
_DocsIfMCmtsDepiPhbPolicyTable_Object = MibTable
docsIfMCmtsDepiPhbPolicyTable = _DocsIfMCmtsDepiPhbPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1)
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyTable.setDescription("The policy rules that apply to DOCSIS traffic (traffic profiles) of a DEPI session. Traffic Profiles are ways to discriminate specific traffic flows for QOS treatment in the CIN and EQAM device. The main function of this table is to map the DOCSIS SF egress traffic to the Converged Interconnect Network PHB configuration; thus, from the M-CMTS to the EQAM IP host Ingress port, the QOS levels are defined properly. In D-MPT mode this table is only applicable to PHB egress marking for the CIN. In PSP mode this table is referenced PHBID CIN (referenced by docsIfMCmtsDepiSessionConfigCinPhbIdPolicy) The CIN PHBs is operator specific. The CIN per-hub-Behavior of this table accomplishes: o DOCSIS MAPs, DOCSIS MAC messages and PacketCable VoIP PHBID are configured in a reserved policy tag 'ExpediteForwardCIN' traffic. This policy has a 'permanent' storage. o Data traffic (per DOCSIS Service Flows) is assigned to PBHIDs based on Admission policies rules, e.g., Service Class Name, DOCSIS specific parameters, etc. This table only deals with policies based with SCN. Other traffic descriptor rules are vendor dependent.")
_DocsIfMCmtsDepiPhbPolicyEntry_Object = MibTableRow
docsIfMCmtsDepiPhbPolicyEntry = _DocsIfMCmtsDepiPhbPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1, 1)
)
docsIfMCmtsDepiPhbPolicyEntry.setIndexNames(
    (0, "DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiPhbPolicyTag"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyEntry.setDescription("The conceptual Table entry. A consumer of this table uses a lexicographical matching of entries to apply the respective policy, e.g., this table is used for two types of policy assignments: When referenced by an instance of docsIfMCmtsDepiSessionConfigCinPhbIdPolicy, the value of docsIfMCmtsDepiPhbPolicySCN is passed to the CIN PHBID handler to encapsulate the SF payload with DEPI tunnel PHBID. It means different DOCSIS traffic profiles are assigned to different PHBIDs for the CIN transport.")


class _DocsIfMCmtsDepiPhbPolicyTag_Type(SnmpAdminString):
    """Custom type docsIfMCmtsDepiPhbPolicyTag based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_DocsIfMCmtsDepiPhbPolicyTag_Type.__name__ = "SnmpAdminString"
_DocsIfMCmtsDepiPhbPolicyTag_Object = MibTableColumn
docsIfMCmtsDepiPhbPolicyTag = _DocsIfMCmtsDepiPhbPolicyTag_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1, 1, 1),
    _DocsIfMCmtsDepiPhbPolicyTag_Type()
)
docsIfMCmtsDepiPhbPolicyTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyTag.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyTag.setDescription("The index of the policy.")


class _DocsIfMCmtsDepiPhbPolicySCN_Type(SnmpAdminString):
    """Custom type docsIfMCmtsDepiPhbPolicySCN based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_DocsIfMCmtsDepiPhbPolicySCN_Type.__name__ = "SnmpAdminString"
_DocsIfMCmtsDepiPhbPolicySCN_Object = MibTableColumn
docsIfMCmtsDepiPhbPolicySCN = _DocsIfMCmtsDepiPhbPolicySCN_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1, 1, 2),
    _DocsIfMCmtsDepiPhbPolicySCN_Type()
)
docsIfMCmtsDepiPhbPolicySCN.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicySCN.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicySCN.setDescription("The Service Class Name used to map DOCSIS traffic to DEPI Flow IDs and/or CIN PHBIDs. This value is not null terminated as other DOCSIS interfaces defines SCN.")


class _DocsIfMCmtsDepiPhbPolicyCinPhbId_Type(Unsigned32):
    """Custom type docsIfMCmtsDepiPhbPolicyCinPhbId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_DocsIfMCmtsDepiPhbPolicyCinPhbId_Type.__name__ = "Unsigned32"
_DocsIfMCmtsDepiPhbPolicyCinPhbId_Object = MibTableColumn
docsIfMCmtsDepiPhbPolicyCinPhbId = _DocsIfMCmtsDepiPhbPolicyCinPhbId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1, 1, 3),
    _DocsIfMCmtsDepiPhbPolicyCinPhbId_Type()
)
docsIfMCmtsDepiPhbPolicyCinPhbId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyCinPhbId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyCinPhbId.setDescription("The CIN PHBID assigned to transport the DOCSIS traffic that matches docsIfMCmtsDepiPhbPolicySCN for the related DEPI session.")
_DocsIfMCmtsDepiPhbPolicyStorage_Type = StorageType
_DocsIfMCmtsDepiPhbPolicyStorage_Object = MibTableColumn
docsIfMCmtsDepiPhbPolicyStorage = _DocsIfMCmtsDepiPhbPolicyStorage_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1, 1, 4),
    _DocsIfMCmtsDepiPhbPolicyStorage_Type()
)
docsIfMCmtsDepiPhbPolicyStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyStorage.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyStorage.setDescription("The storage realization of this entry 'permanent' columnar objects allow write access.")
_DocsIfMCmtsDepiPhbPolicyRowStatus_Type = RowStatus
_DocsIfMCmtsDepiPhbPolicyRowStatus_Object = MibTableColumn
docsIfMCmtsDepiPhbPolicyRowStatus = _DocsIfMCmtsDepiPhbPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 1, 1, 5),
    _DocsIfMCmtsDepiPhbPolicyRowStatus_Type()
)
docsIfMCmtsDepiPhbPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsDepiPhbPolicyRowStatus.setDescription("The status of this conceptual table. Changes in this columnar objects while this entry is active will take effect on new DOCSIS packets being mapped by this policy entry.")
_DocsIfMCmtsQosServiceFlowExtTable_Object = MibTable
docsIfMCmtsQosServiceFlowExtTable = _DocsIfMCmtsQosServiceFlowExtTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 2)
)
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtTable.setDescription("This table contains M-CMTS Extensions of the DOCSIS Service Flow table to describe DEPI QOS associations to Service Flows. DEPI Connection Control Table indicates the policies to apply any time a new DOCSIS Service Flow is added to the M-CMTS Downstream interface.")
_DocsIfMCmtsQosServiceFlowExtEntry_Object = MibTableRow
docsIfMCmtsQosServiceFlowExtEntry = _DocsIfMCmtsQosServiceFlowExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 2, 1)
)
docsIfMCmtsQosServiceFlowExtEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtEntry.setDescription("An entry in the table exists for each Service Flow ID of a M-CMTS Downstream Interface type. This table is an extension of DocsQosServiceFlowEntry.")


class _DocsIfMCmtsQosServiceFlowExtDepiFlowId_Type(Unsigned32):
    """Custom type docsIfMCmtsQosServiceFlowExtDepiFlowId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_DocsIfMCmtsQosServiceFlowExtDepiFlowId_Type.__name__ = "Unsigned32"
_DocsIfMCmtsQosServiceFlowExtDepiFlowId_Object = MibTableColumn
docsIfMCmtsQosServiceFlowExtDepiFlowId = _DocsIfMCmtsQosServiceFlowExtDepiFlowId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 2, 1, 1),
    _DocsIfMCmtsQosServiceFlowExtDepiFlowId_Type()
)
docsIfMCmtsQosServiceFlowExtDepiFlowId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtDepiFlowId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtDepiFlowId.setDescription("The DEPI Flow ID associated with this Service Flow.")


class _DocsIfMCmtsQosServiceFlowExtCinPhbId_Type(Unsigned32):
    """Custom type docsIfMCmtsQosServiceFlowExtCinPhbId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_DocsIfMCmtsQosServiceFlowExtCinPhbId_Type.__name__ = "Unsigned32"
_DocsIfMCmtsQosServiceFlowExtCinPhbId_Object = MibTableColumn
docsIfMCmtsQosServiceFlowExtCinPhbId = _DocsIfMCmtsQosServiceFlowExtCinPhbId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 2, 1, 2),
    _DocsIfMCmtsQosServiceFlowExtCinPhbId_Type()
)
docsIfMCmtsQosServiceFlowExtCinPhbId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtCinPhbId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtCinPhbId.setDescription("The CIN PHBID associated with this Service Flow.")
_DocsIfMCmtsQosServiceFlowExtDepiIfIndex_Type = InterfaceIndexOrZero
_DocsIfMCmtsQosServiceFlowExtDepiIfIndex_Object = MibTableColumn
docsIfMCmtsQosServiceFlowExtDepiIfIndex = _DocsIfMCmtsQosServiceFlowExtDepiIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 1, 4, 2, 2, 1, 3),
    _DocsIfMCmtsQosServiceFlowExtDepiIfIndex_Type()
)
docsIfMCmtsQosServiceFlowExtDepiIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtDepiIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsQosServiceFlowExtDepiIfIndex.setDescription("The ifIndex of the M-CMTS DS interface pertaining to this Service flow.")
_DocsIfMCmtsConformance_ObjectIdentity = ObjectIdentity
docsIfMCmtsConformance = _DocsIfMCmtsConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2)
)
_DocsIfMCmtsCompliances_ObjectIdentity = ObjectIdentity
docsIfMCmtsCompliances = _DocsIfMCmtsCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 1)
)
_DocsIfMCmtsGroups_ObjectIdentity = ObjectIdentity
docsIfMCmtsGroups = _DocsIfMCmtsGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 2)
)

# Managed Objects groups

docsIfMCmtsBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 2, 1)
)
docsIfMCmtsBaseGroup.setObjects(
      *(("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigCableMacIfIndex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigAddrType"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigLocalAddr"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigRemoteAddr"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigL2TPv3HeaderType"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigMethod"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigTSID"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigDEPIMode"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigRsrcAllocReq"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigCinPhbIdPolicy"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigSyncEnabled"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigSyncInterval"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigPhyParamsFlag"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelFrequency"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelModulation"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelInterleave"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelPower"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelAnnex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelSymbolRateM"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelSymbolRateN"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelOutputRate"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelBurstSize"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigStorage"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigRowStatus"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionConfigChannelId"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoCfgIndex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoUdpPort"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoMaxPayload"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoPathPayload"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoRsrcAllocResp"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoConnCtrlID"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoEQAMSessionID"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoOwner"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoState"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoErrorCode"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoCreationTime"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoStorage"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocPhbId"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocFlowId"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocUdpPort"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocPolicyScnTags"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocStorage"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiRsrcAllocRowStatus"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionInfoOutOfSequencePkts"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLatencyInterval"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLatencyThrshld"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinEventLevel"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLastValue"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLastValueIfIndex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLatencyValueLastTime"))
)
if mibBuilder.loadTexts:
    docsIfMCmtsBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsBaseGroup.setDescription("Group of objects implemented in M-CMTS compliant devices.")

docsIfMCmtsCoreGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 2, 2)
)
docsIfMCmtsCoreGroup.setObjects(
      *(("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsCoreDownstreamPhyDependencies"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsCoreDownstreamType"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsQosServiceFlowExtDepiFlowId"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsQosServiceFlowExtCinPhbId"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsQosServiceFlowExtDepiIfIndex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLatencyPerfValue"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiSessionCinLatencyTime"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiPhbPolicySCN"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiPhbPolicyCinPhbId"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiPhbPolicyStorage"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsDepiPhbPolicyRowStatus"))
)
if mibBuilder.loadTexts:
    docsIfMCmtsCoreGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsCoreGroup.setDescription("Group of objects implemented in M-CMTS Core compliant devices.")

docsIfMCmtsEqamDevGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 2, 3)
)
docsIfMCmtsEqamDevGroup.setObjects(
      *(("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamTSID"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamPhyDependencies"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamDevicePhyParamLock"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamAllocationType"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamAllocationStatus"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamAllocationTimeout"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamDRRPAdvertizing"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamUdpPortMapping"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabFrequency"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabBandwidth"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabPower"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabModulation"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabInterleaver"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabJ83Annex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabConcurrentServices"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabServicesTransport"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDownstreamCapabMuting"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGroupDependencyGroupID"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGroupDependencyType"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownPhysicalIndex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownBandwidth"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownPower"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownModulation"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownInterleave"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlogCfgDownAnnex"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownSymbolRateM"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownSymbolRateN"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownLockParams"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownExecutionCode"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownErrorsCount"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamGlobCfgDownRowStatus"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsChannelBlockNumberChannels"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsChannelBlockCfgNumberChannels"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsChannelBlockMute"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsChannelBlockTestType"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsChannelBlockTestIfIndex"))
)
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDevGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfMCmtsEqamDevGroup.setDescription("Group of objects implemented in M-CMTS EQAM compliant devices.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsIfMCmtsCoreDeviceCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 1, 1)
)
docsIfMCmtsCoreDeviceCompliance.setObjects(
      *(("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsBaseGroup"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsCoreGroup"))
)
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDeviceCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIfMCmtsCoreDeviceCompliance.setDescription("The compliance statement for M-CMTS Core compliant devices.")

docsIfMCmtsEQAMCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6, 2, 1, 2)
)
docsIfMCmtsEQAMCompliance.setObjects(
      *(("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsBaseGroup"),
        ("DOCS-IF-M-CMTS-MIB", "docsIfMCmtsEqamDevGroup"),
        ("DOCS-IF-M-CMTS-MIB", "entityPhysicalGroup"),
        ("DOCS-IF-M-CMTS-MIB", "entityPhysical2Group"),
        ("DOCS-IF-M-CMTS-MIB", "entityPhysical3Group"),
        ("DOCS-IF-M-CMTS-MIB", "entityGeneralGroup"),
        ("DOCS-IF-M-CMTS-MIB", "entityLogical2Group"),
        ("DOCS-IF-M-CMTS-MIB", "entityMappingGroup"))
)
if mibBuilder.loadTexts:
    docsIfMCmtsEQAMCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIfMCmtsEQAMCompliance.setDescription("The compliance statement for M-CMTS EQAM compliant devices.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-IF-M-CMTS-MIB",
    **{"docsIfMCmtsMib": docsIfMCmtsMib,
       "docsIfMCmtsNotifications": docsIfMCmtsNotifications,
       "docsIfMCmtsObjects": docsIfMCmtsObjects,
       "docsIfMCmtsBaseObjects": docsIfMCmtsBaseObjects,
       "docsIfMCmtsBaseAdmin": docsIfMCmtsBaseAdmin,
       "docsPHYParamFixValue": docsPHYParamFixValue,
       "docsPHYParamSameValue": docsPHYParamSameValue,
       "docsPHYParamAdjacentValues": docsPHYParamAdjacentValues,
       "docsPHYParamFrequencyRange": docsPHYParamFrequencyRange,
       "docsIfMCmtsCoreObjects": docsIfMCmtsCoreObjects,
       "docsIfMCmtsCoreDownstreamTable": docsIfMCmtsCoreDownstreamTable,
       "docsIfMCmtsCoreDownstreamEntry": docsIfMCmtsCoreDownstreamEntry,
       "docsIfMCmtsCoreDownstreamType": docsIfMCmtsCoreDownstreamType,
       "docsIfMCmtsCoreDownstreamPhyDependencies": docsIfMCmtsCoreDownstreamPhyDependencies,
       "docsIfMCmtsEqamObjects": docsIfMCmtsEqamObjects,
       "docsIfMCmtsEqamDownstreamTable": docsIfMCmtsEqamDownstreamTable,
       "docsIfMCmtsEqamDownstreamEntry": docsIfMCmtsEqamDownstreamEntry,
       "docsIfMCmtsEqamDownstreamTSID": docsIfMCmtsEqamDownstreamTSID,
       "docsIfMCmtsEqamDownstreamPhyDependencies": docsIfMCmtsEqamDownstreamPhyDependencies,
       "docsIfMCmtsEqamDownstreamDevicePhyParamLock": docsIfMCmtsEqamDownstreamDevicePhyParamLock,
       "docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock": docsIfMCmtsEqamDownstreamDeviceConfigPhyParamLock,
       "docsIfMCmtsEqamDownstreamAllocationType": docsIfMCmtsEqamDownstreamAllocationType,
       "docsIfMCmtsEqamDownstreamAllocationStatus": docsIfMCmtsEqamDownstreamAllocationStatus,
       "docsIfMCmtsEqamDownstreamAllocationTimeout": docsIfMCmtsEqamDownstreamAllocationTimeout,
       "docsIfMCmtsEqamDownstreamDRRPAdvertizing": docsIfMCmtsEqamDownstreamDRRPAdvertizing,
       "docsIfMCmtsEqamDownstreamUdpPortMapping": docsIfMCmtsEqamDownstreamUdpPortMapping,
       "docsIfMCmtsEqamDownstreamCapabilitiesTable": docsIfMCmtsEqamDownstreamCapabilitiesTable,
       "docsIfMCmtsEqamDownstreamCapabilitiesEntry": docsIfMCmtsEqamDownstreamCapabilitiesEntry,
       "docsIfMCmtsEqamDownstreamCapabFrequency": docsIfMCmtsEqamDownstreamCapabFrequency,
       "docsIfMCmtsEqamDownstreamCapabBandwidth": docsIfMCmtsEqamDownstreamCapabBandwidth,
       "docsIfMCmtsEqamDownstreamCapabPower": docsIfMCmtsEqamDownstreamCapabPower,
       "docsIfMCmtsEqamDownstreamCapabModulation": docsIfMCmtsEqamDownstreamCapabModulation,
       "docsIfMCmtsEqamDownstreamCapabInterleaver": docsIfMCmtsEqamDownstreamCapabInterleaver,
       "docsIfMCmtsEqamDownstreamCapabJ83Annex": docsIfMCmtsEqamDownstreamCapabJ83Annex,
       "docsIfMCmtsEqamDownstreamCapabConcurrentServices": docsIfMCmtsEqamDownstreamCapabConcurrentServices,
       "docsIfMCmtsEqamDownstreamCapabServicesTransport": docsIfMCmtsEqamDownstreamCapabServicesTransport,
       "docsIfMCmtsEqamDownstreamCapabMuting": docsIfMCmtsEqamDownstreamCapabMuting,
       "docsIfMCmtsEqamGroupDependencyTable": docsIfMCmtsEqamGroupDependencyTable,
       "docsIfMCmtsEqamGroupDependencyEntry": docsIfMCmtsEqamGroupDependencyEntry,
       "docsIfMCmtsEqamGroupDependencyPhyParam": docsIfMCmtsEqamGroupDependencyPhyParam,
       "docsIfMCmtsEqamGroupDependencyPhysicalIndex": docsIfMCmtsEqamGroupDependencyPhysicalIndex,
       "docsIfMCmtsEqamGroupDependencyGroupID": docsIfMCmtsEqamGroupDependencyGroupID,
       "docsIfMCmtsEqamGroupDependencyType": docsIfMCmtsEqamGroupDependencyType,
       "docsIfMCmtsEqamGlobCfgDownTable": docsIfMCmtsEqamGlobCfgDownTable,
       "docsIfMCmtsEqamGlobCfgDownEntry": docsIfMCmtsEqamGlobCfgDownEntry,
       "docsIfMCmtsEqamGlobCfgDownIndex": docsIfMCmtsEqamGlobCfgDownIndex,
       "docsIfMCmtsEqamGlobCfgDownPhysicalIndex": docsIfMCmtsEqamGlobCfgDownPhysicalIndex,
       "docsIfMCmtsEqamGlobCfgDownBandwidth": docsIfMCmtsEqamGlobCfgDownBandwidth,
       "docsIfMCmtsEqamGlobCfgDownPower": docsIfMCmtsEqamGlobCfgDownPower,
       "docsIfMCmtsEqamGlobCfgDownModulation": docsIfMCmtsEqamGlobCfgDownModulation,
       "docsIfMCmtsEqamGlobCfgDownInterleave": docsIfMCmtsEqamGlobCfgDownInterleave,
       "docsIfMCmtsEqamGlogCfgDownAnnex": docsIfMCmtsEqamGlogCfgDownAnnex,
       "docsIfMCmtsEqamGlobCfgDownSymbolRateM": docsIfMCmtsEqamGlobCfgDownSymbolRateM,
       "docsIfMCmtsEqamGlobCfgDownSymbolRateN": docsIfMCmtsEqamGlobCfgDownSymbolRateN,
       "docsIfMCmtsEqamGlobCfgDownLockParams": docsIfMCmtsEqamGlobCfgDownLockParams,
       "docsIfMCmtsEqamGlobCfgDownExecutionCode": docsIfMCmtsEqamGlobCfgDownExecutionCode,
       "docsIfMCmtsEqamGlobCfgDownErrorsCount": docsIfMCmtsEqamGlobCfgDownErrorsCount,
       "docsIfMCmtsEqamGlobCfgDownRowStatus": docsIfMCmtsEqamGlobCfgDownRowStatus,
       "docsIfMCmtsChannelBlockTable": docsIfMCmtsChannelBlockTable,
       "docsIfMCmtsChannelBlockEntry": docsIfMCmtsChannelBlockEntry,
       "docsIfMCmtsChannelBlockPhysicalIndex": docsIfMCmtsChannelBlockPhysicalIndex,
       "docsIfMCmtsChannelBlockNumberChannels": docsIfMCmtsChannelBlockNumberChannels,
       "docsIfMCmtsChannelBlockCfgNumberChannels": docsIfMCmtsChannelBlockCfgNumberChannels,
       "docsIfMCmtsChannelBlockMute": docsIfMCmtsChannelBlockMute,
       "docsIfMCmtsChannelBlockTestType": docsIfMCmtsChannelBlockTestType,
       "docsIfMCmtsChannelBlockTestIfIndex": docsIfMCmtsChannelBlockTestIfIndex,
       "docsIfMCmtsDepiObjects": docsIfMCmtsDepiObjects,
       "docsIfMCmtsDepiSessionObjects": docsIfMCmtsDepiSessionObjects,
       "docsIfMCmtsDepiSessionConfigTable": docsIfMCmtsDepiSessionConfigTable,
       "docsIfMCmtsDepiSessionConfigEntry": docsIfMCmtsDepiSessionConfigEntry,
       "docsIfMCmtsDepiSessionConfigIndex": docsIfMCmtsDepiSessionConfigIndex,
       "docsIfMCmtsDepiSessionConfigCableMacIfIndex": docsIfMCmtsDepiSessionConfigCableMacIfIndex,
       "docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex": docsIfMCmtsDepiSessionConfigCableMCmtsDownIfIndex,
       "docsIfMCmtsDepiSessionConfigAddrType": docsIfMCmtsDepiSessionConfigAddrType,
       "docsIfMCmtsDepiSessionConfigLocalAddr": docsIfMCmtsDepiSessionConfigLocalAddr,
       "docsIfMCmtsDepiSessionConfigRemoteAddr": docsIfMCmtsDepiSessionConfigRemoteAddr,
       "docsIfMCmtsDepiSessionConfigL2TPv3HeaderType": docsIfMCmtsDepiSessionConfigL2TPv3HeaderType,
       "docsIfMCmtsDepiSessionConfigMethod": docsIfMCmtsDepiSessionConfigMethod,
       "docsIfMCmtsDepiSessionConfigTSID": docsIfMCmtsDepiSessionConfigTSID,
       "docsIfMCmtsDepiSessionConfigDEPIMode": docsIfMCmtsDepiSessionConfigDEPIMode,
       "docsIfMCmtsDepiSessionConfigRsrcAllocReq": docsIfMCmtsDepiSessionConfigRsrcAllocReq,
       "docsIfMCmtsDepiSessionConfigCinPhbIdPolicy": docsIfMCmtsDepiSessionConfigCinPhbIdPolicy,
       "docsIfMCmtsDepiSessionConfigSyncEnabled": docsIfMCmtsDepiSessionConfigSyncEnabled,
       "docsIfMCmtsDepiSessionConfigSyncInterval": docsIfMCmtsDepiSessionConfigSyncInterval,
       "docsIfMCmtsDepiSessionConfigPhyParamsFlag": docsIfMCmtsDepiSessionConfigPhyParamsFlag,
       "docsIfMCmtsDepiSessionConfigChannelFrequency": docsIfMCmtsDepiSessionConfigChannelFrequency,
       "docsIfMCmtsDepiSessionConfigChannelModulation": docsIfMCmtsDepiSessionConfigChannelModulation,
       "docsIfMCmtsDepiSessionConfigChannelInterleave": docsIfMCmtsDepiSessionConfigChannelInterleave,
       "docsIfMCmtsDepiSessionConfigChannelPower": docsIfMCmtsDepiSessionConfigChannelPower,
       "docsIfMCmtsDepiSessionConfigChannelAnnex": docsIfMCmtsDepiSessionConfigChannelAnnex,
       "docsIfMCmtsDepiSessionConfigChannelSymbolRateM": docsIfMCmtsDepiSessionConfigChannelSymbolRateM,
       "docsIfMCmtsDepiSessionConfigChannelSymbolRateN": docsIfMCmtsDepiSessionConfigChannelSymbolRateN,
       "docsIfMCmtsDepiSessionConfigChannelOutputRate": docsIfMCmtsDepiSessionConfigChannelOutputRate,
       "docsIfMCmtsDepiSessionConfigChannelBurstSize": docsIfMCmtsDepiSessionConfigChannelBurstSize,
       "docsIfMCmtsDepiSessionConfigStorage": docsIfMCmtsDepiSessionConfigStorage,
       "docsIfMCmtsDepiSessionConfigRowStatus": docsIfMCmtsDepiSessionConfigRowStatus,
       "docsIfMCmtsDepiSessionConfigChannelId": docsIfMCmtsDepiSessionConfigChannelId,
       "docsIfMCmtsDepiSessionInfoTable": docsIfMCmtsDepiSessionInfoTable,
       "docsIfMCmtsDepiSessionInfoEntry": docsIfMCmtsDepiSessionInfoEntry,
       "docsIfMCmtsDepiSessionInfoCfgIndex": docsIfMCmtsDepiSessionInfoCfgIndex,
       "docsIfMCmtsDepiSessionInfoUdpPort": docsIfMCmtsDepiSessionInfoUdpPort,
       "docsIfMCmtsDepiSessionInfoMaxPayload": docsIfMCmtsDepiSessionInfoMaxPayload,
       "docsIfMCmtsDepiSessionInfoPathPayload": docsIfMCmtsDepiSessionInfoPathPayload,
       "docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs": docsIfMCmtsDepiSessionInfoIncludeDOCSISMsgs,
       "docsIfMCmtsDepiSessionInfoRsrcAllocResp": docsIfMCmtsDepiSessionInfoRsrcAllocResp,
       "docsIfMCmtsDepiSessionInfoConnCtrlID": docsIfMCmtsDepiSessionInfoConnCtrlID,
       "docsIfMCmtsDepiSessionInfoEQAMSessionID": docsIfMCmtsDepiSessionInfoEQAMSessionID,
       "docsIfMCmtsDepiSessionInfoOwner": docsIfMCmtsDepiSessionInfoOwner,
       "docsIfMCmtsDepiSessionInfoState": docsIfMCmtsDepiSessionInfoState,
       "docsIfMCmtsDepiSessionInfoErrorCode": docsIfMCmtsDepiSessionInfoErrorCode,
       "docsIfMCmtsDepiSessionInfoCreationTime": docsIfMCmtsDepiSessionInfoCreationTime,
       "docsIfMCmtsDepiSessionInfoStorage": docsIfMCmtsDepiSessionInfoStorage,
       "docsIfMCmtsDepiRsrcAllocTable": docsIfMCmtsDepiRsrcAllocTable,
       "docsIfMCmtsDepiRsrcAllocEntry": docsIfMCmtsDepiRsrcAllocEntry,
       "docsIfMCmtsDepiRsrcAllocIndex": docsIfMCmtsDepiRsrcAllocIndex,
       "docsIfMCmtsDepiRsrcAllocSeq": docsIfMCmtsDepiRsrcAllocSeq,
       "docsIfMCmtsDepiRsrcAllocPhbId": docsIfMCmtsDepiRsrcAllocPhbId,
       "docsIfMCmtsDepiRsrcAllocFlowId": docsIfMCmtsDepiRsrcAllocFlowId,
       "docsIfMCmtsDepiRsrcAllocUdpPort": docsIfMCmtsDepiRsrcAllocUdpPort,
       "docsIfMCmtsDepiRsrcAllocPolicyScnTags": docsIfMCmtsDepiRsrcAllocPolicyScnTags,
       "docsIfMCmtsDepiRsrcAllocStorage": docsIfMCmtsDepiRsrcAllocStorage,
       "docsIfMCmtsDepiRsrcAllocRowStatus": docsIfMCmtsDepiRsrcAllocRowStatus,
       "docsIfMCmtsDepiSessionStatsTable": docsIfMCmtsDepiSessionStatsTable,
       "docsIfMCmtsDepiSessionStatsEntry": docsIfMCmtsDepiSessionStatsEntry,
       "docsIfMCmtsDepiSessionInfoOutOfSequencePkts": docsIfMCmtsDepiSessionInfoOutOfSequencePkts,
       "docsIfMCmtsDepiSessionCinLatency": docsIfMCmtsDepiSessionCinLatency,
       "docsIfMCmtsDepiSessionCinLatencyInterval": docsIfMCmtsDepiSessionCinLatencyInterval,
       "docsIfMCmtsDepiSessionCinLatencyThrshld": docsIfMCmtsDepiSessionCinLatencyThrshld,
       "docsIfMCmtsDepiSessionCinEventLevel": docsIfMCmtsDepiSessionCinEventLevel,
       "docsIfMCmtsDepiSessionCinLastValue": docsIfMCmtsDepiSessionCinLastValue,
       "docsIfMCmtsDepiSessionCinLastValueIfIndex": docsIfMCmtsDepiSessionCinLastValueIfIndex,
       "docsIfMCmtsDepiSessionCinLatencyValueLastTime": docsIfMCmtsDepiSessionCinLatencyValueLastTime,
       "docsIfMCmtsDepiSessionCinLatencyPerfTable": docsIfMCmtsDepiSessionCinLatencyPerfTable,
       "docsIfMCmtsDepiSessionCinLatencyPerfEntry": docsIfMCmtsDepiSessionCinLatencyPerfEntry,
       "docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq": docsIfMCmtsDepiSessionCinLatencyPerfIntervalSeq,
       "docsIfMCmtsDepiSessionCinLatencyPerfValue": docsIfMCmtsDepiSessionCinLatencyPerfValue,
       "docsIfMCmtsDepiSessionCinLatencyTime": docsIfMCmtsDepiSessionCinLatencyTime,
       "docsIfMCmtsDepiQosObjects": docsIfMCmtsDepiQosObjects,
       "docsIfMCmtsDepiPhbPolicyTable": docsIfMCmtsDepiPhbPolicyTable,
       "docsIfMCmtsDepiPhbPolicyEntry": docsIfMCmtsDepiPhbPolicyEntry,
       "docsIfMCmtsDepiPhbPolicyTag": docsIfMCmtsDepiPhbPolicyTag,
       "docsIfMCmtsDepiPhbPolicySCN": docsIfMCmtsDepiPhbPolicySCN,
       "docsIfMCmtsDepiPhbPolicyCinPhbId": docsIfMCmtsDepiPhbPolicyCinPhbId,
       "docsIfMCmtsDepiPhbPolicyStorage": docsIfMCmtsDepiPhbPolicyStorage,
       "docsIfMCmtsDepiPhbPolicyRowStatus": docsIfMCmtsDepiPhbPolicyRowStatus,
       "docsIfMCmtsQosServiceFlowExtTable": docsIfMCmtsQosServiceFlowExtTable,
       "docsIfMCmtsQosServiceFlowExtEntry": docsIfMCmtsQosServiceFlowExtEntry,
       "docsIfMCmtsQosServiceFlowExtDepiFlowId": docsIfMCmtsQosServiceFlowExtDepiFlowId,
       "docsIfMCmtsQosServiceFlowExtCinPhbId": docsIfMCmtsQosServiceFlowExtCinPhbId,
       "docsIfMCmtsQosServiceFlowExtDepiIfIndex": docsIfMCmtsQosServiceFlowExtDepiIfIndex,
       "docsIfMCmtsConformance": docsIfMCmtsConformance,
       "docsIfMCmtsCompliances": docsIfMCmtsCompliances,
       "docsIfMCmtsCoreDeviceCompliance": docsIfMCmtsCoreDeviceCompliance,
       "docsIfMCmtsEQAMCompliance": docsIfMCmtsEQAMCompliance,
       "docsIfMCmtsGroups": docsIfMCmtsGroups,
       "docsIfMCmtsBaseGroup": docsIfMCmtsBaseGroup,
       "docsIfMCmtsCoreGroup": docsIfMCmtsCoreGroup,
       "docsIfMCmtsEqamDevGroup": docsIfMCmtsEqamDevGroup}
)
