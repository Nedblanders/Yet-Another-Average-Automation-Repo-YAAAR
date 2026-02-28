# SNMP MIB module (DOCS-DRF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-DRF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:25:34 2026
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

(docsIfDownstreamChannelEntry,) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfDownstreamChannelEntry")

(PhysicalIndex,
 PhysicalIndexOrZero) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "PhysicalIndexOrZero")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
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

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

docsDrfMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23)
)
if mibBuilder.loadTexts:
    docsDrfMib.setRevisions(
        ("2007-12-06 00:00",)
    )
if mibBuilder.loadTexts:
    docsDrfMib.setLastUpdated("200712060000Z")
if mibBuilder.loadTexts:
    docsDrfMib.setOrganization("Cable Television Laboratories, Inc")
if mibBuilder.loadTexts:
    docsDrfMib.setContactInfo("Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, Colorado 80027-9750 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    docsDrfMib.setDescription("This MIB module contains the management objects for the management of the Downstream RF Interface specification. Copyright 1999-2007 Cable Television Laboratories, Inc. All rights reserved.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_DocsDrfNotifications_ObjectIdentity = ObjectIdentity
docsDrfNotifications = _DocsDrfNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 0)
)
_DocsDrfObjects_ObjectIdentity = ObjectIdentity
docsDrfObjects = _DocsDrfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1)
)
_DocsDrfRegistry_ObjectIdentity = ObjectIdentity
docsDrfRegistry = _DocsDrfRegistry_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 1)
)
if mibBuilder.loadTexts:
    docsDrfRegistry.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfRegistry.setDescription("Registration point for M-CMTS characterization of PHY parameters dependencies.")
_DocsDrfPhyParamFixValue_ObjectIdentity = ObjectIdentity
docsDrfPhyParamFixValue = _DocsDrfPhyParamFixValue_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsDrfPhyParamFixValue.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfPhyParamFixValue.setDescription("Indicates that this PHY parameter is fixed and cannot be changed.")
_DocsDrfPhyParamSameValue_ObjectIdentity = ObjectIdentity
docsDrfPhyParamSameValue = _DocsDrfPhyParamSameValue_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 1, 2)
)
if mibBuilder.loadTexts:
    docsDrfPhyParamSameValue.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfPhyParamSameValue.setDescription("Indicates that the PHY parameter value is the same for the elements in a dependency group; thus, a change in the PHY parameter of an element in the group will change the PHY parameter value in the other elements of the dependency group.")
_DocsDrfPhyParamAdjacentValues_ObjectIdentity = ObjectIdentity
docsDrfPhyParamAdjacentValues = _DocsDrfPhyParamAdjacentValues_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 1, 3)
)
if mibBuilder.loadTexts:
    docsDrfPhyParamAdjacentValues.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfPhyParamAdjacentValues.setDescription("Indicates that the PHY parameter has an adjacency or sequence pattern for the elements in a dependency group e.g., A group of channels all using J.83 Annex A, may set frequencies in the group by setting a 6 MHz spacing between the channels in the group. Vendors may rather use a more detailed vendor-specific OBJECT-IDENTITY or a table pointer to describe this type of PHY parameter dependency.")
_DocsDrfPhyParamFrequencyRange_ObjectIdentity = ObjectIdentity
docsDrfPhyParamFrequencyRange = _DocsDrfPhyParamFrequencyRange_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 1, 4)
)
if mibBuilder.loadTexts:
    docsDrfPhyParamFrequencyRange.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfPhyParamFrequencyRange.setDescription("This object indicates that the frequency in a TSID Group is constrained to a frequency range. Vendors may extend the MIB construct containing this reference to detail such constraints or rather use a more detailed vendor-specific OBJECT-IDENTITY or a table pointer to describe the frequency range supported.")
_DocsDrfDownstreamTable_Object = MibTable
docsDrfDownstreamTable = _DocsDrfDownstreamTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 2)
)
if mibBuilder.loadTexts:
    docsDrfDownstreamTable.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamTable.setDescription("Extensions for the DOCSIS RFI Downstream docsIfDownstreamChannelTable.")
_DocsDrfDownstreamEntry_Object = MibTableRow
docsDrfDownstreamEntry = _DocsDrfDownstreamEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 2, 1)
)
if mibBuilder.loadTexts:
    docsDrfDownstreamEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamEntry.setDescription("A conceptual row for this table. There is a corresponding entry for each entry of docsIfDownstreamChannelTable.")


class _DocsDrfDownstreamPhyDependencies_Type(Bits):
    """Custom type docsDrfDownstreamPhyDependencies based on Bits"""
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

_DocsDrfDownstreamPhyDependencies_Type.__name__ = "Bits"
_DocsDrfDownstreamPhyDependencies_Object = MibTableColumn
docsDrfDownstreamPhyDependencies = _DocsDrfDownstreamPhyDependencies_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 2, 1, 1),
    _DocsDrfDownstreamPhyDependencies_Type()
)
docsDrfDownstreamPhyDependencies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamPhyDependencies.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamPhyDependencies.setDescription("The summary of the Downstream Interface dependencies based on the constraints of docsDrfGroupDependencyEntry. A BIT position set to '1' indicates the PHY parameter belongs to a dependency group. A BIT position set to '0', indicates the PHY parameter does not belong to a dependency group. For Interfaces configured via DEPI this information is reflected in the DEPI session as DEPI TSID group dependencies. If this object value is the zero-length string, it indicates this interface is configurable via DEPI but no session is currently active.")
_DocsDrfDownstreamCapabilitiesTable_Object = MibTable
docsDrfDownstreamCapabilitiesTable = _DocsDrfDownstreamCapabilitiesTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3)
)
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabilitiesTable.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabilitiesTable.setDescription("This table contains the QAM channel capabilities for the Downstream Interface PHY parameters.")
_DocsDrfDownstreamCapabilitiesEntry_Object = MibTableRow
docsDrfDownstreamCapabilitiesEntry = _DocsDrfDownstreamCapabilitiesEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1)
)
docsDrfDownstreamCapabilitiesEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabilitiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabilitiesEntry.setDescription("A conceptual row for this table.")


class _DocsDrfDownstreamCapabFrequency_Type(Bits):
    """Custom type docsDrfDownstreamCapabFrequency based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("adjacentChannel", 1),
          ("adjacentChannelOrder", 2))
    )

_DocsDrfDownstreamCapabFrequency_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabFrequency_Object = MibTableColumn
docsDrfDownstreamCapabFrequency = _DocsDrfDownstreamCapabFrequency_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 1),
    _DocsDrfDownstreamCapabFrequency_Type()
)
docsDrfDownstreamCapabFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabFrequency.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabFrequency.setDescription("The QAM channel frequency capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel frequency value has dependencies with other QAM channels and an entry that includes this QAM channel is in in docsDrfGroupDependencyTable for the PHY parameter 'frequency'. 'adjacentChannel' BIT set to '1' indicates the QAM channel frequencies in the dependency group (DEPI TSID group) are adjacent and constrained in a frequency range based on the number of QAM channels in the dependency group. 'adjacentChannelOrder' BIT set to '1' indicates the QAM channel frequency adjacency is based in the QAM channel sequence like entPhysicalParentRelPos in EntPhysicalTable or other vendor sequence. e.g., a dependency group of four QAM channels with 'adjacentChannelOrder' BIT set to '1': The 4th QAM channel in the sequence gets a frequency assignment f + 1*bandwidth when the frequency value of the 3rd QAM channel in the sequence is set to f. Similarly the 1st QAM channel in the sequence gets a frequency assignment of f - 2*bandwidth and the 2nd QAM channels gets a frequency of f -1*bandwidth. 'adjacentChannel' 'adjacentChannelOrder' BITs may be set to '1' when a dependency group includes the QAM channel of this M-CMTS Downstream interface and the value of the object docsDrfGroupDependencyType is docsDrfPhyParamAdjacentValues. 'adjacentChannel' BIT may be set to '1' if 'qamDependency' BIT is set to '1'. The same way, 'adjacentChannelOrder' BIT may be set to '1' and implies 'adjacentChannel' BIT is set to '1'.")


class _DocsDrfDownstreamCapabBandwidth_Type(Bits):
    """Custom type docsDrfDownstreamCapabBandwidth based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("chan6Mhz", 1),
          ("chan8Mhz", 2))
    )

_DocsDrfDownstreamCapabBandwidth_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabBandwidth_Object = MibTableColumn
docsDrfDownstreamCapabBandwidth = _DocsDrfDownstreamCapabBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 2),
    _DocsDrfDownstreamCapabBandwidth_Type()
)
docsDrfDownstreamCapabBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabBandwidth.setDescription("The QAM channel Bandwidth capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel bandwidth value has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. 'chan6Mhz' set to '1' indicates 6 MHz channel width support. 'chan8Mhz' set to '1' indicates 8 MHz channel width support. When 'qamDependency' BIT is set to '1', a set to the channel bandwidth PHY parameter of a QAM channels in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue), sets the same channel bandwidth value to all QAM channels in the dependency group.")


class _DocsDrfDownstreamCapabPower_Type(Bits):
    """Custom type docsDrfDownstreamCapabPower based on Bits"""
    namedValues = NamedValues(
        ("qamDependency", 0)
    )

_DocsDrfDownstreamCapabPower_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabPower_Object = MibTableColumn
docsDrfDownstreamCapabPower = _DocsDrfDownstreamCapabPower_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 3),
    _DocsDrfDownstreamCapabPower_Type()
)
docsDrfDownstreamCapabPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabPower.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabPower.setDescription("The QAM channel Power capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel power value has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. When 'qamDependency' BIT is set to '1', a set to the power level PHY parameter of a QAM channels in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue), sets the same power level to all QAM channels in the dependency group.")


class _DocsDrfDownstreamCapabModulation_Type(Bits):
    """Custom type docsDrfDownstreamCapabModulation based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("qam64", 1),
          ("qam256", 2))
    )

_DocsDrfDownstreamCapabModulation_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabModulation_Object = MibTableColumn
docsDrfDownstreamCapabModulation = _DocsDrfDownstreamCapabModulation_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 4),
    _DocsDrfDownstreamCapabModulation_Type()
)
docsDrfDownstreamCapabModulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabModulation.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabModulation.setDescription("The QAM channel Modulation capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel modulation value has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. 'qam64' set to '1' indicates 64 QAM modulation support. 'qam256' set to '1' indicates 256 QAM modulation support. When 'qamDependency' BIT is set to '1', a set to the modulation PHY parameter of a QAM channels in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue), sets the same modulation type to all QAM channels in the dependency group.")


class _DocsDrfDownstreamCapabInterleaver_Type(Bits):
    """Custom type docsDrfDownstreamCapabInterleaver based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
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

_DocsDrfDownstreamCapabInterleaver_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabInterleaver_Object = MibTableColumn
docsDrfDownstreamCapabInterleaver = _DocsDrfDownstreamCapabInterleaver_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 5),
    _DocsDrfDownstreamCapabInterleaver_Type()
)
docsDrfDownstreamCapabInterleaver.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabInterleaver.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabInterleaver.setDescription("The QAM channel Interleaver capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel interleave value has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. 'taps8Increment16' set to '1' indicates the support of j = 8, i = 16 interleave. 'taps16Increment8' set to '1' indicates the support of j = 16, i = 8 interleave. 'taps32Increment4' set to '1' indicates the support of j = 32, i = 4 interleave. 'taps64Increment2' set to '1' indicates the support of j = 64, i = 2 interleave. 'taps128Increment1' set to '1' indicates the support of j = 128, i = 1 interleave. 'taps12increment17' set to '1' indicates the support of j = 12, i = 17 interleave. 'taps128increment2' set to '1' indicates the support of j = 128, i = 2 interleave. 'taps128increment3' set to '1' indicates the support of j = 128, i = 3 interleave. 'taps128increment4' set to '1' indicates the support of j = 128, i = 4 interleave. 'taps128increment5' set to '1' indicates the support of j = 128, i = 5 interleave. 'taps128increment6' set to '1' indicates the support of j = 128, i = 6 interleave. 'taps128increment7' set to '1' indicates the support of j = 128, i = 7 interleave. 'taps128increment8' set to '1' indicates the support of j = 128, i = 8 interleave. When 'qamDependency' BIT is set to '1', a set to the interleave PHY parameter of a QAM channels in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue), sets the same Interleave value to all QAM channels in the dependency group.")


class _DocsDrfDownstreamCapabJ83Annex_Type(Bits):
    """Custom type docsDrfDownstreamCapabJ83Annex based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("annexA", 1),
          ("annexB", 2),
          ("annexC", 3))
    )

_DocsDrfDownstreamCapabJ83Annex_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabJ83Annex_Object = MibTableColumn
docsDrfDownstreamCapabJ83Annex = _DocsDrfDownstreamCapabJ83Annex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 6),
    _DocsDrfDownstreamCapabJ83Annex_Type()
)
docsDrfDownstreamCapabJ83Annex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabJ83Annex.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabJ83Annex.setDescription("The QAM channel J.83 Annex Capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel J.83 Annex value has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. 'annexA' set to '1' indicates J.83 Annex A support. 'annexB' set to '1' indicates J.83 Annex B support. 'annexC' set to '1' indicates J.83 Annex C support. When 'qamDependency' BIT is set to '1', a set to the J.83 Annex PHY parameter of a QAM channels in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue), sets the same J.83 Annex value to all QAM channels in the dependency group.")


class _DocsDrfDownstreamCapabConcurrentServices_Type(Bits):
    """Custom type docsDrfDownstreamCapabConcurrentServices based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("videoAndDocsis", 1))
    )

_DocsDrfDownstreamCapabConcurrentServices_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabConcurrentServices_Object = MibTableColumn
docsDrfDownstreamCapabConcurrentServices = _DocsDrfDownstreamCapabConcurrentServices_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 7),
    _DocsDrfDownstreamCapabConcurrentServices_Type()
)
docsDrfDownstreamCapabConcurrentServices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabConcurrentServices.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabConcurrentServices.setDescription("The QAM channel Concurrent Services Capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel is part of a dependency group that supports concurrent services mode as indicated in docsDrfGroupDependencyTable. 'videoAndDocsis' BIT set to '1' indicates video transport and DOCSIS transport can be supported simultaneously. Video and DOCSIS transport service types are described in docsDrfDownstreamCapabServicesTransport.")


class _DocsDrfDownstreamCapabServicesTransport_Type(Bits):
    """Custom type docsDrfDownstreamCapabServicesTransport based on Bits"""
    namedValues = NamedValues(
        *(("qamDependency", 0),
          ("mpeg2OverIP", 1),
          ("dmpt", 2),
          ("psp", 3))
    )

_DocsDrfDownstreamCapabServicesTransport_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabServicesTransport_Object = MibTableColumn
docsDrfDownstreamCapabServicesTransport = _DocsDrfDownstreamCapabServicesTransport_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 8),
    _DocsDrfDownstreamCapabServicesTransport_Type()
)
docsDrfDownstreamCapabServicesTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabServicesTransport.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabServicesTransport.setDescription("The QAM channel Services transports modes Capabilities. 'qamDependency' BIT set to '1' indicates the QAM channel Service transport type has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. 'mpeg2OverIP' set to '1' indicates video transports as conventional VoD is supported (known as MPT mode, MPEG-2 transport). 'dmpt' set to 1 indicates DOCSIS MPT mode (D-MPT) support. 'psp' set to 1 indicates DOCSIS Packet Streaming Protocol mode (PSP) support. When 'qamDependency' BIT is set to '1', a request to set a QAM channel to a service type in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue) may be rejected.")


class _DocsDrfDownstreamCapabMuting_Type(Bits):
    """Custom type docsDrfDownstreamCapabMuting based on Bits"""
    namedValues = NamedValues(
        ("qamDependency", 0)
    )

_DocsDrfDownstreamCapabMuting_Type.__name__ = "Bits"
_DocsDrfDownstreamCapabMuting_Object = MibTableColumn
docsDrfDownstreamCapabMuting = _DocsDrfDownstreamCapabMuting_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 3, 1, 9),
    _DocsDrfDownstreamCapabMuting_Type()
)
docsDrfDownstreamCapabMuting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabMuting.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfDownstreamCapabMuting.setDescription("The QAM channel muting capabilities. 'qamDependency' BIT set to '1' indicates the QAM Mute state has dependencies with other QAM channels as indicated in docsDrfGroupDependencyTable. When 'qamDependency' BIT is set to '1', a request to mute a QAM channels in a dependency group (with docsDrfGroupDependencyType set to docsDrfPhyParamSameValue), sets all QAM channels in the dependency group to mute.")
_DocsDrfGroupDependencyTable_Object = MibTable
docsDrfGroupDependencyTable = _DocsDrfGroupDependencyTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 4)
)
if mibBuilder.loadTexts:
    docsDrfGroupDependencyTable.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyTable.setDescription("This table describes the rules that identify groups of QAM channels with PHY parameters dependencies. A PHY parameter dependency group means that a set to a QAM channel parameter may affect the value of other QAM Channels in the group. TSID is a broadcast term borrowed by the M-CMTS architecture to represent a unique identifier of QAM channels in the M-CMTS architecture. TSID Group is the DEPI concept of a set of QAM channels with a PHY parameter dependency. This module refers to TSID group as a PHY dependency Group. This table uses the ENTITY-MIB physical component structure to allows the managed system to describe the QAM channels' PHY parameters dependencies. A management entity can use the information from this table to generate the DEPI TSID Groups. Examples of PHY dependencies could be usage of adjacent frequencies, or QAM channels of RF ports restricted, or same interleaver value, modulation and J.83 Annex value. Additional details and rules to describe the PHY parameter dependency is indicated in docsDrfGroupDependencyType. Vendors may extend via other MIB modules the usage of docsDrfGroupDependencyType.")
_DocsDrfGroupDependencyEntry_Object = MibTableRow
docsDrfGroupDependencyEntry = _DocsDrfGroupDependencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 4, 1)
)
docsDrfGroupDependencyEntry.setIndexNames(
    (0, "DOCS-DRF-MIB", "docsDrfGroupDependencyPhyParam"),
    (0, "DOCS-DRF-MIB", "docsDrfGroupDependencyPhysicalIndex"),
)
if mibBuilder.loadTexts:
    docsDrfGroupDependencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyEntry.setDescription("A conceptual row of this table. QAM channels are modeled as PhysicalClass 'port' from the ENTITY-MIB. An QAM channel can be represented as part of an entity MIB containment tree as follows: chassis(device) .container(Slot) .module(field-replaceable-module) .module ( Physical RF spigot) . port (QAM channel) PhysicalClass 'stack' is left optional and not included as a reference or examples for this table. Based on the hardware capabilities the Agent will create entries in this table including the entPhysicalEntry of the close element to the root (e.g., up to 'chassis' or 'stack') including the PHY parameter of the dependency as part of the entry index The Aggregation is then defined as all the QAM channels (entity PhysicalClass = 'port') below the tree as indicated in entyPhysicalContainsTable. Logical or software dependencies of the QAM channels PHY parameters in addition to the hardware dependency entries can be present and MUST persist during system re-initialization. The storage realization of hardware dependent entries are 'permanent' or 'readOnly'. The storage realization of logical dependency entries is 'nonVolatile'. PHY parameter dependencies that are logically defined may be present in this table but its configuration is outside of the scope of this MIB Module, including the definition of simulated Physical components such backplane types or modules accomplish its logical grouping. PHY parameters with no Physical entities associated in this table indicate no PHY dependencies for certain groups of QAM channels. Administrative changes to the docsDrfGroupDependencyPhyParamLock are preserved in non-volatile memory upon system re-initialization. Note that any change in the system due to the insertion or removal or components will reset to factory default the entries associated with those components. An entry in this table is reflected in the MIB object docsIfMExtDownstreamTSIDGroupPhyParamFlag for individual QAM channels. A recursive method to find the PHY dependency group of an QAM channel A, PHY parameter X is as follows: The parent tree of QAM channel A is recursively calculated by navigating entyPhysicalContainsTable from bottom to top Pi(P1..Pn) The list Mj (M1..Mn) of docsDrfGroupDependencyPhysicalIndex represents the values from this table with PHY parameter docsDrfGroupDependencyPhyParam X and/or 'all' The list Qi (Q1..n) is the list of matches of Mi in Pi Qi with the lower position in the entyPhysicalContainsTable is selected Qy and My is the group criteria selected. All QAM channels Bi below My are candidates for inclusion in the dependency group. Each Bi is verified as A for its own BPi parent tree to verify that in effect My is the lowest denominator in Mi BPi intersection to become part of the Dependency Group of A.")


class _DocsDrfGroupDependencyPhyParam_Type(Integer32):
    """Custom type docsDrfGroupDependencyPhyParam based on Integer32"""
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


_DocsDrfGroupDependencyPhyParam_Type.__name__ = "Integer32"
_DocsDrfGroupDependencyPhyParam_Object = MibTableColumn
docsDrfGroupDependencyPhyParam = _DocsDrfGroupDependencyPhyParam_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 4, 1, 1),
    _DocsDrfGroupDependencyPhyParam_Type()
)
docsDrfGroupDependencyPhyParam.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyPhyParam.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyPhyParam.setDescription("This object represents the type of PHY parameter that may have dependencies when setting an individual object in the dependency group. The value 'all' may be used as a wildcard to indicate all PHY parameters have dependencies. The other enumeration values are common QAM PHY parameters. The opposite to 'all' is 'noDependencies', which indicates no dependencies in PHY parameters, but is only used to indicate no dependencies across all the device. Thus, when used, 'noDependencies' is accompanied by docsDrfGroupDependencyPhysicalIndex '0' as the only entry in the table. In this way it is clearly distinguished when a device has dependencies instead of an empty table.")
_DocsDrfGroupDependencyPhysicalIndex_Type = PhysicalIndexOrZero
_DocsDrfGroupDependencyPhysicalIndex_Object = MibTableColumn
docsDrfGroupDependencyPhysicalIndex = _DocsDrfGroupDependencyPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 4, 1, 2),
    _DocsDrfGroupDependencyPhysicalIndex_Type()
)
docsDrfGroupDependencyPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyPhysicalIndex.setDescription("Indicates the physical element from where the PHY parameter dependency for QAM channels is derived. All the QAM channels elements under this Physical index will belong to a dependency group of the specified PHY parameter.")


class _DocsDrfGroupDependencyGroupID_Type(Unsigned32):
    """Custom type docsDrfGroupDependencyGroupID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_DocsDrfGroupDependencyGroupID_Type.__name__ = "Unsigned32"
_DocsDrfGroupDependencyGroupID_Object = MibTableColumn
docsDrfGroupDependencyGroupID = _DocsDrfGroupDependencyGroupID_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 4, 1, 3),
    _DocsDrfGroupDependencyGroupID_Type()
)
docsDrfGroupDependencyGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyGroupID.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyGroupID.setDescription("The internal ID assigned for the QAM channels in the dependency group. The value of this object is unique in the scope of the PHY parameter being mapped.")
_DocsDrfGroupDependencyType_Type = AutonomousType
_DocsDrfGroupDependencyType_Object = MibTableColumn
docsDrfGroupDependencyType = _DocsDrfGroupDependencyType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 4, 1, 4),
    _DocsDrfGroupDependencyType_Type()
)
docsDrfGroupDependencyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyType.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroupDependencyType.setDescription("The description of the type of dependency associated with this dependency group. Basic type of dependencies are docsDrfPhyParamSameValue, docsDrfPhyParamAdjacentValues, docsDrfPhyParamFrequencyRange. Vendors may define their own rules and policies to describe their implementation dependency definitions such as RowPointers to table entries or OBJECT-IDENTITY clauses. If the dependency is not described this object is set to zeroDotZero, although the dependency does exist.")
_DocsDrfChannelBlockTable_Object = MibTable
docsDrfChannelBlockTable = _DocsDrfChannelBlockTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5)
)
if mibBuilder.loadTexts:
    docsDrfChannelBlockTable.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockTable.setDescription("This table configure attributes of block channels and Controls channel Block Tests. A channel block is an ENTITY-MIB containment of PhysicalClass 'module' that represent an RF connector.")
_DocsDrfChannelBlockEntry_Object = MibTableRow
docsDrfChannelBlockEntry = _DocsDrfChannelBlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1)
)
docsDrfChannelBlockEntry.setIndexNames(
    (0, "DOCS-DRF-MIB", "docsDrfChannelBlockPhysicalIndex"),
)
if mibBuilder.loadTexts:
    docsDrfChannelBlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockEntry.setDescription("The conceptual row of this table. Entries in this table are created at system Initialization for Block Channels compliant to DRFI Specification. Sets in entries of this table persist after system initialization.")
_DocsDrfChannelBlockPhysicalIndex_Type = PhysicalIndex
_DocsDrfChannelBlockPhysicalIndex_Object = MibTableColumn
docsDrfChannelBlockPhysicalIndex = _DocsDrfChannelBlockPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1, 1),
    _DocsDrfChannelBlockPhysicalIndex_Type()
)
docsDrfChannelBlockPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsDrfChannelBlockPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockPhysicalIndex.setDescription("The Physical Index of the QAM Channel Block.")
_DocsDrfChannelBlockNumberChannels_Type = Unsigned32
_DocsDrfChannelBlockNumberChannels_Object = MibTableColumn
docsDrfChannelBlockNumberChannels = _DocsDrfChannelBlockNumberChannels_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1, 2),
    _DocsDrfChannelBlockNumberChannels_Type()
)
docsDrfChannelBlockNumberChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfChannelBlockNumberChannels.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockNumberChannels.setDescription("The Number of QAM Channels N associated with this entry. The value of this attribute corresponds to the number of channels that can be transmitted from this block")
_DocsDrfChannelBlockCfgNumberChannels_Type = Unsigned32
_DocsDrfChannelBlockCfgNumberChannels_Object = MibTableColumn
docsDrfChannelBlockCfgNumberChannels = _DocsDrfChannelBlockCfgNumberChannels_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1, 3),
    _DocsDrfChannelBlockCfgNumberChannels_Type()
)
docsDrfChannelBlockCfgNumberChannels.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsDrfChannelBlockCfgNumberChannels.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockCfgNumberChannels.setDescription("The Number of QAM Channels N' to configure for the QAM block. This number corresponds to the number of channels that are configured to be currently transmitted by the block. The maximum number of channels per block follows the consideration of maximum number of digital channels in a headend described in the DRFI specification. As a rule N' is valid if it is less than or equal to N. In addition N minimal requirements consist of even numbers and 1 (one QAM channel per Block Channel). Odd number of QAM channels per Block Channel are optional for implementation. A Set to an invalid value or not supported value returns Error 'wrongValue'.")
_DocsDrfChannelBlockMute_Type = TruthValue
_DocsDrfChannelBlockMute_Object = MibTableColumn
docsDrfChannelBlockMute = _DocsDrfChannelBlockMute_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1, 4),
    _DocsDrfChannelBlockMute_Type()
)
docsDrfChannelBlockMute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsDrfChannelBlockMute.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockMute.setDescription("The Mute control object for the Block Channel A set to this object to 'true' is reflected in ifOperStatus set to 'down' of the QAM channels associated to the block Channel. The opposite, a set to this object to 'false', is not necessarily reflected as ifOperStatus set to 'up' since other interface conditions might prevent such status.")


class _DocsDrfChannelBlockTestType_Type(Integer32):
    """Custom type docsDrfChannelBlockTestType based on Integer32"""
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


_DocsDrfChannelBlockTestType_Type.__name__ = "Integer32"
_DocsDrfChannelBlockTestType_Object = MibTableColumn
docsDrfChannelBlockTestType = _DocsDrfChannelBlockTestType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1, 5),
    _DocsDrfChannelBlockTestType_Type()
)
docsDrfChannelBlockTestType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsDrfChannelBlockTestType.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockTestType.setDescription("A set of in-service and out-of-service test modes. The value 'noTest'(1) is the normal condition after reinitialization where the QAM channels are expected in operation. 'noTest' It is also used to take out of testing mode a QAM channel within the block. In-service tests modes: 'offOthersNormal' It is the condition where the QAM Channel indicated in docsDrfChannelBlockTestIfIndex has its carrier suppressed and the other channels in the Block Channel are operational. 'allOff' All QAM channel carriers in the channel block are Suppressed. 'onOthersOff' It is the condition where the QAM channel indicated in docsDrfChannelBlockTestIfIndex is in operation and the other QAM channels in the channel Block have their carriers suppressed. Out-of-service test modes: 'cwOnOthersOff' It is the condition where the QAM channel indicated in docsDrfChannelBlockTestIfIndex transmits a continuous wave (CW) while the other QAM channels in the channel Block have their carriers suppressed. 'cwOnOthersNormal' It is the condition where the QAM channel indicated in docsDrfChannelBlockTestIfIndex transmits a continuous wave (CW) while the other QAM channels in the channel Block are operational. 'clockTest' It is the condition where the QAM channel indicated in docsDrfChannelBlockTestIfIndex transmits a sequence of alternating -1 and 1 symbols. This object value does not persist after system Reinitialization. The value of this object is meaningless if docsDrfChannelBlockTestIfIndex is set to zero.")
_DocsDrfChannelBlockTestIfIndex_Type = InterfaceIndexOrZero
_DocsDrfChannelBlockTestIfIndex_Object = MibTableColumn
docsDrfChannelBlockTestIfIndex = _DocsDrfChannelBlockTestIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 1, 5, 1, 6),
    _DocsDrfChannelBlockTestIfIndex_Type()
)
docsDrfChannelBlockTestIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsDrfChannelBlockTestIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfChannelBlockTestIfIndex.setDescription("The ifIndex of the QAM channel to perform the QAM channel test. A Set to a value that does not correspond to a QAM Channel within the Block channel returns error 'wrongValue'. A set to zero stops a current test execution.")
_DocsDrfConformance_ObjectIdentity = ObjectIdentity
docsDrfConformance = _DocsDrfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2)
)
_DocsDrfCompliances_ObjectIdentity = ObjectIdentity
docsDrfCompliances = _DocsDrfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2, 1)
)
_DocsDrfGroups_ObjectIdentity = ObjectIdentity
docsDrfGroups = _DocsDrfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2, 2)
)
docsIfDownstreamChannelEntry.registerAugmentions(
    ("DOCS-DRF-MIB",
     "docsDrfDownstreamEntry")
)
docsDrfDownstreamEntry.setIndexNames(*docsIfDownstreamChannelEntry.getIndexNames())

# Managed Objects groups

docsDrfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2, 2, 1)
)
docsDrfGroup.setObjects(
      *(("DOCS-DRF-MIB", "docsDrfDownstreamCapabFrequency"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabBandwidth"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabPower"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabModulation"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabInterleaver"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabJ83Annex"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabConcurrentServices"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabServicesTransport"),
        ("DOCS-DRF-MIB", "docsDrfDownstreamCapabMuting"),
        ("DOCS-DRF-MIB", "docsDrfGroupDependencyGroupID"),
        ("DOCS-DRF-MIB", "docsDrfGroupDependencyType"),
        ("DOCS-DRF-MIB", "docsDrfChannelBlockNumberChannels"),
        ("DOCS-DRF-MIB", "docsDrfChannelBlockCfgNumberChannels"),
        ("DOCS-DRF-MIB", "docsDrfChannelBlockMute"),
        ("DOCS-DRF-MIB", "docsDrfChannelBlockTestType"),
        ("DOCS-DRF-MIB", "docsDrfChannelBlockTestIfIndex"))
)
if mibBuilder.loadTexts:
    docsDrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfGroup.setDescription("Group of objects implemented in M-CMTS compliant devices.")

docsDrfCmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2, 2, 2)
)
docsDrfCmtsGroup.setObjects(
    ("DOCS-DRF-MIB", "docsDrfDownstreamPhyDependencies")
)
if mibBuilder.loadTexts:
    docsDrfCmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsDrfCmtsGroup.setDescription("Group of objects speficic for CMTS.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsDrfDeviceCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2, 1, 1)
)
docsDrfDeviceCompliance.setObjects(
    ("DOCS-DRF-MIB", "docsDrfGroup")
)
if mibBuilder.loadTexts:
    docsDrfDeviceCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsDrfDeviceCompliance.setDescription("The compliance statement DOCSIS DRFI compliant devices.")

docsDrfCmtsCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 23, 2, 1, 2)
)
docsDrfCmtsCompliance.setObjects(
      *(("DOCS-DRF-MIB", "docsDrfGroup"),
        ("DOCS-DRF-MIB", "docsDrfCmtsGroup"))
)
if mibBuilder.loadTexts:
    docsDrfCmtsCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsDrfCmtsCompliance.setDescription("The compliance statement for CMTS compliant devices.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-DRF-MIB",
    **{"docsDrfMib": docsDrfMib,
       "docsDrfNotifications": docsDrfNotifications,
       "docsDrfObjects": docsDrfObjects,
       "docsDrfRegistry": docsDrfRegistry,
       "docsDrfPhyParamFixValue": docsDrfPhyParamFixValue,
       "docsDrfPhyParamSameValue": docsDrfPhyParamSameValue,
       "docsDrfPhyParamAdjacentValues": docsDrfPhyParamAdjacentValues,
       "docsDrfPhyParamFrequencyRange": docsDrfPhyParamFrequencyRange,
       "docsDrfDownstreamTable": docsDrfDownstreamTable,
       "docsDrfDownstreamEntry": docsDrfDownstreamEntry,
       "docsDrfDownstreamPhyDependencies": docsDrfDownstreamPhyDependencies,
       "docsDrfDownstreamCapabilitiesTable": docsDrfDownstreamCapabilitiesTable,
       "docsDrfDownstreamCapabilitiesEntry": docsDrfDownstreamCapabilitiesEntry,
       "docsDrfDownstreamCapabFrequency": docsDrfDownstreamCapabFrequency,
       "docsDrfDownstreamCapabBandwidth": docsDrfDownstreamCapabBandwidth,
       "docsDrfDownstreamCapabPower": docsDrfDownstreamCapabPower,
       "docsDrfDownstreamCapabModulation": docsDrfDownstreamCapabModulation,
       "docsDrfDownstreamCapabInterleaver": docsDrfDownstreamCapabInterleaver,
       "docsDrfDownstreamCapabJ83Annex": docsDrfDownstreamCapabJ83Annex,
       "docsDrfDownstreamCapabConcurrentServices": docsDrfDownstreamCapabConcurrentServices,
       "docsDrfDownstreamCapabServicesTransport": docsDrfDownstreamCapabServicesTransport,
       "docsDrfDownstreamCapabMuting": docsDrfDownstreamCapabMuting,
       "docsDrfGroupDependencyTable": docsDrfGroupDependencyTable,
       "docsDrfGroupDependencyEntry": docsDrfGroupDependencyEntry,
       "docsDrfGroupDependencyPhyParam": docsDrfGroupDependencyPhyParam,
       "docsDrfGroupDependencyPhysicalIndex": docsDrfGroupDependencyPhysicalIndex,
       "docsDrfGroupDependencyGroupID": docsDrfGroupDependencyGroupID,
       "docsDrfGroupDependencyType": docsDrfGroupDependencyType,
       "docsDrfChannelBlockTable": docsDrfChannelBlockTable,
       "docsDrfChannelBlockEntry": docsDrfChannelBlockEntry,
       "docsDrfChannelBlockPhysicalIndex": docsDrfChannelBlockPhysicalIndex,
       "docsDrfChannelBlockNumberChannels": docsDrfChannelBlockNumberChannels,
       "docsDrfChannelBlockCfgNumberChannels": docsDrfChannelBlockCfgNumberChannels,
       "docsDrfChannelBlockMute": docsDrfChannelBlockMute,
       "docsDrfChannelBlockTestType": docsDrfChannelBlockTestType,
       "docsDrfChannelBlockTestIfIndex": docsDrfChannelBlockTestIfIndex,
       "docsDrfConformance": docsDrfConformance,
       "docsDrfCompliances": docsDrfCompliances,
       "docsDrfDeviceCompliance": docsDrfDeviceCompliance,
       "docsDrfCmtsCompliance": docsDrfCmtsCompliance,
       "docsDrfGroups": docsDrfGroups,
       "docsDrfGroup": docsDrfGroup,
       "docsDrfCmtsGroup": docsDrfCmtsGroup}
)
