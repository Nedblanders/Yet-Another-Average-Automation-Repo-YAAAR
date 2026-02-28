# SNMP MIB module (DIFFSERV-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DIFFSERV-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:43 2026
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

(Dscp,
 DscpOrAny) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "Dscp",
    "DscpOrAny")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetPortNumber")

(BurstSize,) = mibBuilder.importSymbols(
    "INTEGRATED-SERVICES-MIB",
    "BurstSize")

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
 iso,
 mib_2,
 zeroDotZero) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2",
    "zeroDotZero")

(AutonomousType,
 DisplayString,
 PhysAddress,
 RowPointer,
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

diffServMib = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 97)
)
if mibBuilder.loadTexts:
    diffServMib.setRevisions(
        ("2002-02-07 00:00",)
    )
if mibBuilder.loadTexts:
    diffServMib.setLastUpdated("200202070000Z")
if mibBuilder.loadTexts:
    diffServMib.setOrganization("IETF Differentiated Services WG")
if mibBuilder.loadTexts:
    diffServMib.setContactInfo(" Fred Baker Cisco Systems 1121 Via Del Rey Santa Barbara, CA 93117, USA E-mail: fred@cisco.com Kwok Ho Chan Nortel Networks 600 Technology Park Drive Billerica, MA 01821, USA E-mail: khchan@nortelnetworks.com Andrew Smith Harbour Networks Jiuling Building 21 North Xisanhuan Ave. Beijing, 100089, PRC E-mail: ah_smith@acm.org Differentiated Services Working Group: diffserv@ietf.org")
if mibBuilder.loadTexts:
    diffServMib.setDescription("This MIB defines the objects necessary to manage a device that uses the Differentiated Services Architecture described in RFC 2475. The Conceptual Model of a Differentiated Services Router provides supporting information on how such a router is modeled.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IndexInteger(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An integer which may be used as a table index."


class IndexIntegerNextFree(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An integer which may be used as a new Index in a table. The special value of 0 indicates that no more new entries can be created in the relevant table. When a MIB is used for configuration, an object with this SYNTAX always contains a legal value (if non-zero) for an index that is not currently used in the relevant table. The Command Generator (Network Management Application) reads this variable and uses the (non-zero) value read when creating a new row with an SNMP SET. When the SET is performed, the Command Responder (agent) must determine whether the value is indeed still unused; Two Network Management Applications may attempt to create a row (configuration entry) simultaneously and use the same value. If it is currently unused, the SET succeeds and the Command Responder (agent) changes the value of this object, according to an implementation-specific algorithm. If the value is in use, however, the SET fails. The Network Management Application must then re-read this variable to obtain a new usable value. An OBJECT-TYPE definition using this SYNTAX MUST specify the relevant table for which the object is providing this functionality."


class IfDirection(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inbound", 1),
          ("outbound", 2))
    )

    if mibBuilder.loadTexts:
        description = "IfDirection specifies a direction of data travel on an interface. 'inbound' traffic is operated on during reception from the interface, while 'outbound' traffic is operated on prior to transmission on the interface."


# MIB Managed Objects in the order of their OIDs

_DiffServMIBObjects_ObjectIdentity = ObjectIdentity
diffServMIBObjects = _DiffServMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1)
)
_DiffServDataPath_ObjectIdentity = ObjectIdentity
diffServDataPath = _DiffServDataPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 1)
)
_DiffServDataPathTable_Object = MibTable
diffServDataPathTable = _DiffServDataPathTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 1, 1)
)
if mibBuilder.loadTexts:
    diffServDataPathTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServDataPathTable.setDescription("The data path table contains RowPointers indicating the start of the functional data path for each interface and traffic direction in this device. These may merge, or be separated into parallel data paths.")
_DiffServDataPathEntry_Object = MibTableRow
diffServDataPathEntry = _DiffServDataPathEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 1, 1, 1)
)
diffServDataPathEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DIFFSERV-MIB", "diffServDataPathIfDirection"),
)
if mibBuilder.loadTexts:
    diffServDataPathEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServDataPathEntry.setDescription("An entry in the data path table indicates the start of a single Differentiated Services Functional Data Path in this device. These are associated with individual interfaces, logical or physical, and therefore are instantiated by ifIndex. Therefore, the interface index must have been assigned, according to the procedures applicable to that, before it can be meaningfully used. Generally, this means that the interface must exist. When diffServDataPathStorage is of type nonVolatile, however, this may reflect the configuration for an interface whose ifIndex has been assigned but for which the supporting implementation is not currently present.")
_DiffServDataPathIfDirection_Type = IfDirection
_DiffServDataPathIfDirection_Object = MibTableColumn
diffServDataPathIfDirection = _DiffServDataPathIfDirection_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 1, 1, 1, 1),
    _DiffServDataPathIfDirection_Type()
)
diffServDataPathIfDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServDataPathIfDirection.setStatus("current")
if mibBuilder.loadTexts:
    diffServDataPathIfDirection.setDescription("IfDirection specifies whether the reception or transmission path for this interface is in view.")
_DiffServDataPathStart_Type = RowPointer
_DiffServDataPathStart_Object = MibTableColumn
diffServDataPathStart = _DiffServDataPathStart_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 1, 1, 1, 2),
    _DiffServDataPathStart_Type()
)
diffServDataPathStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServDataPathStart.setStatus("current")
if mibBuilder.loadTexts:
    diffServDataPathStart.setDescription("This selects the first Differentiated Services Functional Data Path Element to handle traffic for this data path. This RowPointer should point to an instance of one of: diffServClfrEntry diffServMeterEntry diffServActionEntry diffServAlgDropEntry diffServQEntry A value of zeroDotZero in this attribute indicates that no Differentiated Services treatment is performed on traffic of this data path. A pointer with the value zeroDotZero normally terminates a functional data path. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")


class _DiffServDataPathStorage_Type(StorageType):
    """Custom type diffServDataPathStorage based on StorageType"""
    defaultValue = 3


_DiffServDataPathStorage_Type.__name__ = "StorageType"
_DiffServDataPathStorage_Object = MibTableColumn
diffServDataPathStorage = _DiffServDataPathStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 1, 1, 1, 3),
    _DiffServDataPathStorage_Type()
)
diffServDataPathStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServDataPathStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServDataPathStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServDataPathStatus_Type = RowStatus
_DiffServDataPathStatus_Object = MibTableColumn
diffServDataPathStatus = _DiffServDataPathStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 1, 1, 1, 4),
    _DiffServDataPathStatus_Type()
)
diffServDataPathStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServDataPathStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServDataPathStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time.")
_DiffServClassifier_ObjectIdentity = ObjectIdentity
diffServClassifier = _DiffServClassifier_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 2)
)
_DiffServClfrNextFree_Type = IndexIntegerNextFree
_DiffServClfrNextFree_Object = MibScalar
diffServClfrNextFree = _DiffServClfrNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 1),
    _DiffServClfrNextFree_Type()
)
diffServClfrNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServClfrNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrNextFree.setDescription("This object contains an unused value for diffServClfrId, or a zero to indicate that none exist.")
_DiffServClfrTable_Object = MibTable
diffServClfrTable = _DiffServClfrTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 2)
)
if mibBuilder.loadTexts:
    diffServClfrTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrTable.setDescription("This table enumerates all the diffserv classifier functional data path elements of this device. The actual classification definitions are defined in diffServClfrElementTable entries belonging to each classifier. An entry in this table, pointed to by a RowPointer specifying an instance of diffServClfrStatus, is frequently used as the name for a set of classifier elements, which all use the index diffServClfrId. Per the semantics of the classifier element table, these entries constitute one or more unordered sets of tests which may be simultaneously applied to a message to classify it. The primary function of this table is to ensure that the value of diffServClfrId is unique before attempting to use it in creating a diffServClfrElementEntry. Therefore, the diffServClfrEntry must be created on the same SET as the diffServClfrElementEntry, or before the diffServClfrElementEntry is created.")
_DiffServClfrEntry_Object = MibTableRow
diffServClfrEntry = _DiffServClfrEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 2, 1)
)
diffServClfrEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServClfrId"),
)
if mibBuilder.loadTexts:
    diffServClfrEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrEntry.setDescription("An entry in the classifier table describes a single classifier. All classifier elements belonging to the same classifier use the classifier's diffServClfrId as part of their index.")
_DiffServClfrId_Type = IndexInteger
_DiffServClfrId_Object = MibTableColumn
diffServClfrId = _DiffServClfrId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 2, 1, 1),
    _DiffServClfrId_Type()
)
diffServClfrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServClfrId.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrId.setDescription("An index that enumerates the classifier entries. Managers should obtain new values for row creation in this table by reading diffServClfrNextFree.")


class _DiffServClfrStorage_Type(StorageType):
    """Custom type diffServClfrStorage based on StorageType"""
    defaultValue = 3


_DiffServClfrStorage_Type.__name__ = "StorageType"
_DiffServClfrStorage_Object = MibTableColumn
diffServClfrStorage = _DiffServClfrStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 2, 1, 2),
    _DiffServClfrStorage_Type()
)
diffServClfrStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServClfrStatus_Type = RowStatus
_DiffServClfrStatus_Object = MibTableColumn
diffServClfrStatus = _DiffServClfrStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 2, 1, 3),
    _DiffServClfrStatus_Type()
)
diffServClfrStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServClfrElementNextFree_Type = IndexIntegerNextFree
_DiffServClfrElementNextFree_Object = MibScalar
diffServClfrElementNextFree = _DiffServClfrElementNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 3),
    _DiffServClfrElementNextFree_Type()
)
diffServClfrElementNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServClfrElementNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementNextFree.setDescription("This object contains an unused value for diffServClfrElementId, or a zero to indicate that none exist.")
_DiffServClfrElementTable_Object = MibTable
diffServClfrElementTable = _DiffServClfrElementTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4)
)
if mibBuilder.loadTexts:
    diffServClfrElementTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementTable.setDescription("The classifier element table enumerates the relationship between classification patterns and subsequent downstream Differentiated Services Functional Data Path elements. diffServClfrElementSpecific points to a filter that specifies the classification parameters. A classifier may use filter tables of different types together. One example of a filter table defined in this MIB is diffServMultiFieldClfrTable, for IP Multi-Field Classifiers (MFCs). Such an entry might identify anything from a single micro-flow (an identifiable sub-session packet stream directed from one sending transport to the receiving transport or transports), or aggregates of those such as the traffic from a host, traffic for an application, or traffic between two hosts using an application and a given DSCP. The standard Behavior Aggregate used in the Differentiated Services Architecture is encoded as a degenerate case of such an aggregate - the traffic using a particular DSCP value. Filter tables for other filter types may be defined elsewhere.")
_DiffServClfrElementEntry_Object = MibTableRow
diffServClfrElementEntry = _DiffServClfrElementEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1)
)
diffServClfrElementEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServClfrId"),
    (0, "DIFFSERV-MIB", "diffServClfrElementId"),
)
if mibBuilder.loadTexts:
    diffServClfrElementEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementEntry.setDescription("An entry in the classifier element table describes a single element of the classifier.")
_DiffServClfrElementId_Type = IndexInteger
_DiffServClfrElementId_Object = MibTableColumn
diffServClfrElementId = _DiffServClfrElementId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1, 1),
    _DiffServClfrElementId_Type()
)
diffServClfrElementId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServClfrElementId.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementId.setDescription("An index that enumerates the Classifier Element entries. Managers obtain new values for row creation in this table by reading diffServClfrElementNextFree.")


class _DiffServClfrElementPrecedence_Type(Unsigned32):
    """Custom type diffServClfrElementPrecedence based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServClfrElementPrecedence_Type.__name__ = "Unsigned32"
_DiffServClfrElementPrecedence_Object = MibTableColumn
diffServClfrElementPrecedence = _DiffServClfrElementPrecedence_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1, 2),
    _DiffServClfrElementPrecedence_Type()
)
diffServClfrElementPrecedence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrElementPrecedence.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementPrecedence.setDescription("The relative order in which classifier elements are applied: higher numbers represent classifier element with higher precedence. Classifier elements with the same order must be unambiguous i.e. they must define non-overlapping patterns, and are considered to be applied simultaneously to the traffic stream. Classifier elements with different order may overlap in their filters: the classifier element with the highest order that matches is taken. On a given interface, there must be a complete classifier in place at all times in the ingress direction. This means one or more filters must match any possible pattern. There is no such requirement in the egress direction.")
_DiffServClfrElementNext_Type = RowPointer
_DiffServClfrElementNext_Object = MibTableColumn
diffServClfrElementNext = _DiffServClfrElementNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1, 3),
    _DiffServClfrElementNext_Type()
)
diffServClfrElementNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrElementNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementNext.setDescription("This attribute provides one branch of the fan-out functionality of a classifier described in the Informal Differentiated Services Model section 4.1. This selects the next Differentiated Services Functional Data Path Element to handle traffic for this data path. This RowPointer should point to an instance of one of: diffServClfrEntry diffServMeterEntry diffServActionEntry diffServAlgDropEntry diffServQEntry A value of zeroDotZero in this attribute indicates no further Differentiated Services treatment is performed on traffic of this data path. The use of zeroDotZero is the normal usage for the last functional data path element of the current data path. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServClfrElementSpecific_Type = RowPointer
_DiffServClfrElementSpecific_Object = MibTableColumn
diffServClfrElementSpecific = _DiffServClfrElementSpecific_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1, 4),
    _DiffServClfrElementSpecific_Type()
)
diffServClfrElementSpecific.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrElementSpecific.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementSpecific.setDescription("A pointer to a valid entry in another table, filter table, that describes the applicable classification parameters, e.g. an entry in diffServMultiFieldClfrTable. The value zeroDotZero is interpreted to match anything not matched by another classifier element - only one such entry may exist for each classifier. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the element is ignored.")


class _DiffServClfrElementStorage_Type(StorageType):
    """Custom type diffServClfrElementStorage based on StorageType"""
    defaultValue = 3


_DiffServClfrElementStorage_Type.__name__ = "StorageType"
_DiffServClfrElementStorage_Object = MibTableColumn
diffServClfrElementStorage = _DiffServClfrElementStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1, 5),
    _DiffServClfrElementStorage_Type()
)
diffServClfrElementStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrElementStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServClfrElementStatus_Type = RowStatus
_DiffServClfrElementStatus_Object = MibTableColumn
diffServClfrElementStatus = _DiffServClfrElementStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 4, 1, 6),
    _DiffServClfrElementStatus_Type()
)
diffServClfrElementStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServClfrElementStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServClfrElementStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServMultiFieldClfrNextFree_Type = IndexIntegerNextFree
_DiffServMultiFieldClfrNextFree_Object = MibScalar
diffServMultiFieldClfrNextFree = _DiffServMultiFieldClfrNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 5),
    _DiffServMultiFieldClfrNextFree_Type()
)
diffServMultiFieldClfrNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrNextFree.setDescription("This object contains an unused value for diffServMultiFieldClfrId, or a zero to indicate that none exist.")
_DiffServMultiFieldClfrTable_Object = MibTable
diffServMultiFieldClfrTable = _DiffServMultiFieldClfrTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6)
)
if mibBuilder.loadTexts:
    diffServMultiFieldClfrTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrTable.setDescription("A table of IP Multi-field Classifier filter entries that a system may use to identify IP traffic.")
_DiffServMultiFieldClfrEntry_Object = MibTableRow
diffServMultiFieldClfrEntry = _DiffServMultiFieldClfrEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1)
)
diffServMultiFieldClfrEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServMultiFieldClfrId"),
)
if mibBuilder.loadTexts:
    diffServMultiFieldClfrEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrEntry.setDescription("An IP Multi-field Classifier entry describes a single filter.")
_DiffServMultiFieldClfrId_Type = IndexInteger
_DiffServMultiFieldClfrId_Object = MibTableColumn
diffServMultiFieldClfrId = _DiffServMultiFieldClfrId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 1),
    _DiffServMultiFieldClfrId_Type()
)
diffServMultiFieldClfrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrId.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrId.setDescription("An index that enumerates the MultiField Classifier filter entries. Managers obtain new values for row creation in this table by reading diffServMultiFieldClfrNextFree.")
_DiffServMultiFieldClfrAddrType_Type = InetAddressType
_DiffServMultiFieldClfrAddrType_Object = MibTableColumn
diffServMultiFieldClfrAddrType = _DiffServMultiFieldClfrAddrType_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 2),
    _DiffServMultiFieldClfrAddrType_Type()
)
diffServMultiFieldClfrAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrAddrType.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrAddrType.setDescription("The type of IP address used by this classifier entry. While other types of addresses are defined in the InetAddressType textual convention, and DNS names, a classifier can only look at packets on the wire. Therefore, this object is limited to IPv4 and IPv6 addresses.")
_DiffServMultiFieldClfrDstAddr_Type = InetAddress
_DiffServMultiFieldClfrDstAddr_Object = MibTableColumn
diffServMultiFieldClfrDstAddr = _DiffServMultiFieldClfrDstAddr_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 3),
    _DiffServMultiFieldClfrDstAddr_Type()
)
diffServMultiFieldClfrDstAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstAddr.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstAddr.setDescription("The IP address to match against the packet's destination IP address. This may not be a DNS name, but may be an IPv4 or IPv6 prefix. diffServMultiFieldClfrDstPrefixLength indicates the number of bits that are relevant.")


class _DiffServMultiFieldClfrDstPrefixLength_Type(InetAddressPrefixLength):
    """Custom type diffServMultiFieldClfrDstPrefixLength based on InetAddressPrefixLength"""
    defaultValue = 0


_DiffServMultiFieldClfrDstPrefixLength_Type.__name__ = "InetAddressPrefixLength"
_DiffServMultiFieldClfrDstPrefixLength_Object = MibTableColumn
diffServMultiFieldClfrDstPrefixLength = _DiffServMultiFieldClfrDstPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 4),
    _DiffServMultiFieldClfrDstPrefixLength_Type()
)
diffServMultiFieldClfrDstPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstPrefixLength.setUnits("bits")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstPrefixLength.setDescription("The length of the CIDR Prefix carried in diffServMultiFieldClfrDstAddr. In IPv4 addresses, a length of 0 indicates a match of any address; a length of 32 indicates a match of a single host address, and a length between 0 and 32 indicates the use of a CIDR Prefix. IPv6 is similar, except that prefix lengths range from 0..128.")
_DiffServMultiFieldClfrSrcAddr_Type = InetAddress
_DiffServMultiFieldClfrSrcAddr_Object = MibTableColumn
diffServMultiFieldClfrSrcAddr = _DiffServMultiFieldClfrSrcAddr_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 5),
    _DiffServMultiFieldClfrSrcAddr_Type()
)
diffServMultiFieldClfrSrcAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcAddr.setDescription("The IP address to match against the packet's source IP address. This may not be a DNS name, but may be an IPv4 or IPv6 prefix. diffServMultiFieldClfrSrcPrefixLength indicates the number of bits that are relevant.")


class _DiffServMultiFieldClfrSrcPrefixLength_Type(InetAddressPrefixLength):
    """Custom type diffServMultiFieldClfrSrcPrefixLength based on InetAddressPrefixLength"""
    defaultValue = 0


_DiffServMultiFieldClfrSrcPrefixLength_Type.__name__ = "InetAddressPrefixLength"
_DiffServMultiFieldClfrSrcPrefixLength_Object = MibTableColumn
diffServMultiFieldClfrSrcPrefixLength = _DiffServMultiFieldClfrSrcPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 6),
    _DiffServMultiFieldClfrSrcPrefixLength_Type()
)
diffServMultiFieldClfrSrcPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcPrefixLength.setUnits("bits")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcPrefixLength.setDescription("The length of the CIDR Prefix carried in diffServMultiFieldClfrSrcAddr. In IPv4 addresses, a length of 0 indicates a match of any address; a length of 32 indicates a match of a single host address, and a length between 0 and 32 indicates the use of a CIDR Prefix. IPv6 is similar, except that prefix lengths range from 0..128.")


class _DiffServMultiFieldClfrDscp_Type(DscpOrAny):
    """Custom type diffServMultiFieldClfrDscp based on DscpOrAny"""
    defaultValue = -1


_DiffServMultiFieldClfrDscp_Type.__name__ = "DscpOrAny"
_DiffServMultiFieldClfrDscp_Object = MibTableColumn
diffServMultiFieldClfrDscp = _DiffServMultiFieldClfrDscp_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 7),
    _DiffServMultiFieldClfrDscp_Type()
)
diffServMultiFieldClfrDscp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDscp.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDscp.setDescription("The value that the DSCP in the packet must have to match this entry. A value of -1 indicates that a specific DSCP value has not been defined and thus all DSCP values are considered a match.")


class _DiffServMultiFieldClfrFlowId_Type(Unsigned32):
    """Custom type diffServMultiFieldClfrFlowId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1048575),
    )


_DiffServMultiFieldClfrFlowId_Type.__name__ = "Unsigned32"
_DiffServMultiFieldClfrFlowId_Object = MibTableColumn
diffServMultiFieldClfrFlowId = _DiffServMultiFieldClfrFlowId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 8),
    _DiffServMultiFieldClfrFlowId_Type()
)
diffServMultiFieldClfrFlowId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrFlowId.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrFlowId.setDescription("The flow identifier in an IPv6 header.")


class _DiffServMultiFieldClfrProtocol_Type(Unsigned32):
    """Custom type diffServMultiFieldClfrProtocol based on Unsigned32"""
    defaultValue = 255

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DiffServMultiFieldClfrProtocol_Type.__name__ = "Unsigned32"
_DiffServMultiFieldClfrProtocol_Object = MibTableColumn
diffServMultiFieldClfrProtocol = _DiffServMultiFieldClfrProtocol_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 9),
    _DiffServMultiFieldClfrProtocol_Type()
)
diffServMultiFieldClfrProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrProtocol.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrProtocol.setDescription("The IP protocol to match against the IPv4 protocol number or the IPv6 Next- Header number in the packet. A value of 255 means match all. Note the protocol number of 255 is reserved by IANA, and Next-Header number of 0 is used in IPv6.")


class _DiffServMultiFieldClfrDstL4PortMin_Type(InetPortNumber):
    """Custom type diffServMultiFieldClfrDstL4PortMin based on InetPortNumber"""
    defaultValue = 0


_DiffServMultiFieldClfrDstL4PortMin_Type.__name__ = "InetPortNumber"
_DiffServMultiFieldClfrDstL4PortMin_Object = MibTableColumn
diffServMultiFieldClfrDstL4PortMin = _DiffServMultiFieldClfrDstL4PortMin_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 10),
    _DiffServMultiFieldClfrDstL4PortMin_Type()
)
diffServMultiFieldClfrDstL4PortMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstL4PortMin.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstL4PortMin.setDescription("The minimum value that the layer-4 destination port number in the packet must have in order to match this classifier entry.")


class _DiffServMultiFieldClfrDstL4PortMax_Type(InetPortNumber):
    """Custom type diffServMultiFieldClfrDstL4PortMax based on InetPortNumber"""
    defaultValue = 65535


_DiffServMultiFieldClfrDstL4PortMax_Type.__name__ = "InetPortNumber"
_DiffServMultiFieldClfrDstL4PortMax_Object = MibTableColumn
diffServMultiFieldClfrDstL4PortMax = _DiffServMultiFieldClfrDstL4PortMax_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 11),
    _DiffServMultiFieldClfrDstL4PortMax_Type()
)
diffServMultiFieldClfrDstL4PortMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstL4PortMax.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrDstL4PortMax.setDescription("The maximum value that the layer-4 destination port number in the packet must have in order to match this classifier entry. This value must be equal to or greater than the value specified for this entry in diffServMultiFieldClfrDstL4PortMin.")


class _DiffServMultiFieldClfrSrcL4PortMin_Type(InetPortNumber):
    """Custom type diffServMultiFieldClfrSrcL4PortMin based on InetPortNumber"""
    defaultValue = 0


_DiffServMultiFieldClfrSrcL4PortMin_Type.__name__ = "InetPortNumber"
_DiffServMultiFieldClfrSrcL4PortMin_Object = MibTableColumn
diffServMultiFieldClfrSrcL4PortMin = _DiffServMultiFieldClfrSrcL4PortMin_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 12),
    _DiffServMultiFieldClfrSrcL4PortMin_Type()
)
diffServMultiFieldClfrSrcL4PortMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcL4PortMin.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcL4PortMin.setDescription("The minimum value that the layer-4 source port number in the packet must have in order to match this classifier entry.")


class _DiffServMultiFieldClfrSrcL4PortMax_Type(InetPortNumber):
    """Custom type diffServMultiFieldClfrSrcL4PortMax based on InetPortNumber"""
    defaultValue = 65535


_DiffServMultiFieldClfrSrcL4PortMax_Type.__name__ = "InetPortNumber"
_DiffServMultiFieldClfrSrcL4PortMax_Object = MibTableColumn
diffServMultiFieldClfrSrcL4PortMax = _DiffServMultiFieldClfrSrcL4PortMax_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 13),
    _DiffServMultiFieldClfrSrcL4PortMax_Type()
)
diffServMultiFieldClfrSrcL4PortMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcL4PortMax.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrSrcL4PortMax.setDescription("The maximum value that the layer-4 source port number in the packet must have in order to match this classifier entry. This value must be equal to or greater than the value specified for this entry in diffServMultiFieldClfrSrcL4PortMin.")


class _DiffServMultiFieldClfrStorage_Type(StorageType):
    """Custom type diffServMultiFieldClfrStorage based on StorageType"""
    defaultValue = 3


_DiffServMultiFieldClfrStorage_Type.__name__ = "StorageType"
_DiffServMultiFieldClfrStorage_Object = MibTableColumn
diffServMultiFieldClfrStorage = _DiffServMultiFieldClfrStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 14),
    _DiffServMultiFieldClfrStorage_Type()
)
diffServMultiFieldClfrStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServMultiFieldClfrStatus_Type = RowStatus
_DiffServMultiFieldClfrStatus_Object = MibTableColumn
diffServMultiFieldClfrStatus = _DiffServMultiFieldClfrStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 2, 6, 1, 15),
    _DiffServMultiFieldClfrStatus_Type()
)
diffServMultiFieldClfrStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServMultiFieldClfrStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServMeter_ObjectIdentity = ObjectIdentity
diffServMeter = _DiffServMeter_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 3)
)
_DiffServMeterNextFree_Type = IndexIntegerNextFree
_DiffServMeterNextFree_Object = MibScalar
diffServMeterNextFree = _DiffServMeterNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 1),
    _DiffServMeterNextFree_Type()
)
diffServMeterNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServMeterNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterNextFree.setDescription("This object contains an unused value for diffServMeterId, or a zero to indicate that none exist.")
_DiffServMeterTable_Object = MibTable
diffServMeterTable = _DiffServMeterTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2)
)
if mibBuilder.loadTexts:
    diffServMeterTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterTable.setDescription("This table enumerates specific meters that a system may use to police a stream of traffic. The traffic stream to be metered is determined by the Differentiated Services Functional Data Path Element(s) upstream of the meter i.e. by the object(s) that point to each entry in this table. This may include all traffic on an interface. Specific meter details are to be found in table entry referenced by diffServMeterSpecific.")
_DiffServMeterEntry_Object = MibTableRow
diffServMeterEntry = _DiffServMeterEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1)
)
diffServMeterEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServMeterId"),
)
if mibBuilder.loadTexts:
    diffServMeterEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterEntry.setDescription("An entry in the meter table describes a single conformance level of a meter.")
_DiffServMeterId_Type = IndexInteger
_DiffServMeterId_Object = MibTableColumn
diffServMeterId = _DiffServMeterId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1, 1),
    _DiffServMeterId_Type()
)
diffServMeterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServMeterId.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterId.setDescription("An index that enumerates the Meter entries. Managers obtain new values for row creation in this table by reading diffServMeterNextFree.")


class _DiffServMeterSucceedNext_Type(RowPointer):
    """Custom type diffServMeterSucceedNext based on RowPointer"""
    defaultValue = (0, 0)


_DiffServMeterSucceedNext_Type.__name__ = "RowPointer"
_DiffServMeterSucceedNext_Object = MibTableColumn
diffServMeterSucceedNext = _DiffServMeterSucceedNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1, 2),
    _DiffServMeterSucceedNext_Type()
)
diffServMeterSucceedNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMeterSucceedNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterSucceedNext.setDescription("If the traffic does conform, this selects the next Differentiated Services Functional Data Path element to handle traffic for this data path. This RowPointer should point to an instance of one of: diffServClfrEntry diffServMeterEntry diffServActionEntry diffServAlgDropEntry diffServQEntry A value of zeroDotZero in this attribute indicates that no further Differentiated Services treatment is performed on traffic of this data path. The use of zeroDotZero is the normal usage for the last functional data path element of the current data path. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")


class _DiffServMeterFailNext_Type(RowPointer):
    """Custom type diffServMeterFailNext based on RowPointer"""
    defaultValue = (0, 0)


_DiffServMeterFailNext_Type.__name__ = "RowPointer"
_DiffServMeterFailNext_Object = MibTableColumn
diffServMeterFailNext = _DiffServMeterFailNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1, 3),
    _DiffServMeterFailNext_Type()
)
diffServMeterFailNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMeterFailNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterFailNext.setDescription("If the traffic does not conform, this selects the next Differentiated Services Functional Data Path element to handle traffic for this data path. This RowPointer should point to an instance of one of: diffServClfrEntry diffServMeterEntry diffServActionEntry diffServAlgDropEntry diffServQEntry A value of zeroDotZero in this attribute indicates no further Differentiated Services treatment is performed on traffic of this data path. The use of zeroDotZero is the normal usage for the last functional data path element of the current data path. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServMeterSpecific_Type = RowPointer
_DiffServMeterSpecific_Object = MibTableColumn
diffServMeterSpecific = _DiffServMeterSpecific_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1, 4),
    _DiffServMeterSpecific_Type()
)
diffServMeterSpecific.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMeterSpecific.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterSpecific.setDescription("This indicates the behavior of the meter by pointing to an entry containing detailed parameters. Note that entries in that specific table must be managed explicitly. For example, diffServMeterSpecific may point to an entry in diffServTBParamTable, which contains an instance of a single set of Token Bucket parameters. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the meter always succeeds.")


class _DiffServMeterStorage_Type(StorageType):
    """Custom type diffServMeterStorage based on StorageType"""
    defaultValue = 3


_DiffServMeterStorage_Type.__name__ = "StorageType"
_DiffServMeterStorage_Object = MibTableColumn
diffServMeterStorage = _DiffServMeterStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1, 5),
    _DiffServMeterStorage_Type()
)
diffServMeterStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMeterStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServMeterStatus_Type = RowStatus
_DiffServMeterStatus_Object = MibTableColumn
diffServMeterStatus = _DiffServMeterStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 3, 2, 1, 6),
    _DiffServMeterStatus_Type()
)
diffServMeterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMeterStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServMeterStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServTBParam_ObjectIdentity = ObjectIdentity
diffServTBParam = _DiffServTBParam_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 4)
)
_DiffServTBParamNextFree_Type = IndexIntegerNextFree
_DiffServTBParamNextFree_Object = MibScalar
diffServTBParamNextFree = _DiffServTBParamNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 1),
    _DiffServTBParamNextFree_Type()
)
diffServTBParamNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServTBParamNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamNextFree.setDescription("This object contains an unused value for diffServTBParamId, or a zero to indicate that none exist.")
_DiffServTBParamTable_Object = MibTable
diffServTBParamTable = _DiffServTBParamTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2)
)
if mibBuilder.loadTexts:
    diffServTBParamTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamTable.setDescription("This table enumerates a single set of token bucket meter parameters that a system may use to police a stream of traffic. Such meters are modeled here as having a single rate and a single burst size. Multiple entries are used when multiple rates/burst sizes are needed.")
_DiffServTBParamEntry_Object = MibTableRow
diffServTBParamEntry = _DiffServTBParamEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1)
)
diffServTBParamEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServTBParamId"),
)
if mibBuilder.loadTexts:
    diffServTBParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamEntry.setDescription("An entry that describes a single set of token bucket parameters.")
_DiffServTBParamId_Type = IndexInteger
_DiffServTBParamId_Object = MibTableColumn
diffServTBParamId = _DiffServTBParamId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 1),
    _DiffServTBParamId_Type()
)
diffServTBParamId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServTBParamId.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamId.setDescription("An index that enumerates the Token Bucket Parameter entries. Managers obtain new values for row creation in this table by reading diffServTBParamNextFree.")
_DiffServTBParamType_Type = AutonomousType
_DiffServTBParamType_Object = MibTableColumn
diffServTBParamType = _DiffServTBParamType_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 2),
    _DiffServTBParamType_Type()
)
diffServTBParamType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServTBParamType.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamType.setDescription("The Metering algorithm associated with the Token Bucket parameters. zeroDotZero indicates this is unknown. Standard values for generic algorithms: diffServTBParamSimpleTokenBucket, diffServTBParamAvgRate, diffServTBParamSrTCMBlind, diffServTBParamSrTCMAware, diffServTBParamTrTCMBlind, diffServTBParamTrTCMAware, and diffServTBParamTswTCM are specified in this MIB as OBJECT- IDENTITYs; additional values may be further specified in other MIBs.")


class _DiffServTBParamRate_Type(Unsigned32):
    """Custom type diffServTBParamRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServTBParamRate_Type.__name__ = "Unsigned32"
_DiffServTBParamRate_Object = MibTableColumn
diffServTBParamRate = _DiffServTBParamRate_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 3),
    _DiffServTBParamRate_Type()
)
diffServTBParamRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServTBParamRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamRate.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    diffServTBParamRate.setDescription("The token-bucket rate, in kilobits per second (kbps). This attribute is used for: 1. CIR in RFC 2697 for srTCM 2. CIR and PIR in RFC 2698 for trTCM 3. CTR and PTR in RFC 2859 for TSWTCM 4. AverageRate in RFC 3290.")
_DiffServTBParamBurstSize_Type = BurstSize
_DiffServTBParamBurstSize_Object = MibTableColumn
diffServTBParamBurstSize = _DiffServTBParamBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 4),
    _DiffServTBParamBurstSize_Type()
)
diffServTBParamBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServTBParamBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamBurstSize.setUnits("Bytes")
if mibBuilder.loadTexts:
    diffServTBParamBurstSize.setDescription("The maximum number of bytes in a single transmission burst. This attribute is used for: 1. CBS and EBS in RFC 2697 for srTCM 2. CBS and PBS in RFC 2698 for trTCM 3. Burst Size in RFC 3290.")


class _DiffServTBParamInterval_Type(Unsigned32):
    """Custom type diffServTBParamInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServTBParamInterval_Type.__name__ = "Unsigned32"
_DiffServTBParamInterval_Object = MibTableColumn
diffServTBParamInterval = _DiffServTBParamInterval_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 5),
    _DiffServTBParamInterval_Type()
)
diffServTBParamInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServTBParamInterval.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    diffServTBParamInterval.setDescription("The time interval used with the token bucket. For: 1. Average Rate Meter, the Informal Differentiated Services Model section 5.2.1, - Delta. 2. Simple Token Bucket Meter, the Informal Differentiated Services Model section 5.1, - time interval t. 3. RFC 2859 TSWTCM, - AVG_INTERVAL. 4. RFC 2697 srTCM, RFC 2698 trTCM, - token bucket update time interval.")


class _DiffServTBParamStorage_Type(StorageType):
    """Custom type diffServTBParamStorage based on StorageType"""
    defaultValue = 3


_DiffServTBParamStorage_Type.__name__ = "StorageType"
_DiffServTBParamStorage_Object = MibTableColumn
diffServTBParamStorage = _DiffServTBParamStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 6),
    _DiffServTBParamStorage_Type()
)
diffServTBParamStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServTBParamStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServTBParamStatus_Type = RowStatus
_DiffServTBParamStatus_Object = MibTableColumn
diffServTBParamStatus = _DiffServTBParamStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 4, 2, 1, 7),
    _DiffServTBParamStatus_Type()
)
diffServTBParamStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServTBParamStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServAction_ObjectIdentity = ObjectIdentity
diffServAction = _DiffServAction_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 5)
)
_DiffServActionNextFree_Type = IndexIntegerNextFree
_DiffServActionNextFree_Object = MibScalar
diffServActionNextFree = _DiffServActionNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 1),
    _DiffServActionNextFree_Type()
)
diffServActionNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServActionNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionNextFree.setDescription("This object contains an unused value for diffServActionId, or a zero to indicate that none exist.")
_DiffServActionTable_Object = MibTable
diffServActionTable = _DiffServActionTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2)
)
if mibBuilder.loadTexts:
    diffServActionTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionTable.setDescription("The Action Table enumerates actions that can be performed to a stream of traffic. Multiple actions can be concatenated. For example, traffic exiting from a meter may be counted, marked, and potentially dropped before entering a queue. Specific actions are indicated by diffServActionSpecific which points to an entry of a specific action type parameterizing the action in detail.")
_DiffServActionEntry_Object = MibTableRow
diffServActionEntry = _DiffServActionEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1)
)
diffServActionEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServActionId"),
)
if mibBuilder.loadTexts:
    diffServActionEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionEntry.setDescription("Each entry in the action table allows description of one specific action to be applied to traffic.")
_DiffServActionId_Type = IndexInteger
_DiffServActionId_Object = MibTableColumn
diffServActionId = _DiffServActionId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1, 1),
    _DiffServActionId_Type()
)
diffServActionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServActionId.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionId.setDescription("An index that enumerates the Action entries. Managers obtain new values for row creation in this table by reading diffServActionNextFree.")
_DiffServActionInterface_Type = InterfaceIndexOrZero
_DiffServActionInterface_Object = MibTableColumn
diffServActionInterface = _DiffServActionInterface_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1, 2),
    _DiffServActionInterface_Type()
)
diffServActionInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServActionInterface.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionInterface.setDescription("The interface index (value of ifIndex) that this action occurs on. This may be derived from the diffServDataPathStartEntry's index by extension through the various RowPointers. However, as this may be difficult for a network management station, it is placed here as well. If this is indeterminate, the value is zero. This is of especial relevance when reporting the counters which may apply to traffic crossing an interface: diffServCountActOctets, diffServCountActPkts, diffServAlgDropOctets, diffServAlgDropPkts, diffServAlgRandomDropOctets, and diffServAlgRandomDropPkts. It is also especially relevant to the queue and scheduler which may be subsequently applied.")


class _DiffServActionNext_Type(RowPointer):
    """Custom type diffServActionNext based on RowPointer"""
    defaultValue = (0, 0)


_DiffServActionNext_Type.__name__ = "RowPointer"
_DiffServActionNext_Object = MibTableColumn
diffServActionNext = _DiffServActionNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1, 3),
    _DiffServActionNext_Type()
)
diffServActionNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServActionNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionNext.setDescription("This selects the next Differentiated Services Functional Data Path Element to handle traffic for this data path. This RowPointer should point to an instance of one of: diffServClfrEntry diffServMeterEntry diffServActionEntry diffServAlgDropEntry diffServQEntry A value of zeroDotZero in this attribute indicates no further Differentiated Services treatment is performed on traffic of this data path. The use of zeroDotZero is the normal usage for the last functional data path element of the current data path. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServActionSpecific_Type = RowPointer
_DiffServActionSpecific_Object = MibTableColumn
diffServActionSpecific = _DiffServActionSpecific_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1, 4),
    _DiffServActionSpecific_Type()
)
diffServActionSpecific.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServActionSpecific.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionSpecific.setDescription("A pointer to an object instance providing additional information for the type of action indicated by this action table entry. For the standard actions defined by this MIB module, this should point to either a diffServDscpMarkActEntry or a diffServCountActEntry. For other actions, it may point to an object instance defined in some other MIB. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the Meter should be treated as if it were not present. This may lead to incorrect policy behavior.")


class _DiffServActionStorage_Type(StorageType):
    """Custom type diffServActionStorage based on StorageType"""
    defaultValue = 3


_DiffServActionStorage_Type.__name__ = "StorageType"
_DiffServActionStorage_Object = MibTableColumn
diffServActionStorage = _DiffServActionStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1, 5),
    _DiffServActionStorage_Type()
)
diffServActionStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServActionStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServActionStatus_Type = RowStatus
_DiffServActionStatus_Object = MibTableColumn
diffServActionStatus = _DiffServActionStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 2, 1, 6),
    _DiffServActionStatus_Type()
)
diffServActionStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServActionStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServActionStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServDscpMarkActTable_Object = MibTable
diffServDscpMarkActTable = _DiffServDscpMarkActTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 3)
)
if mibBuilder.loadTexts:
    diffServDscpMarkActTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServDscpMarkActTable.setDescription("This table enumerates specific DSCPs used for marking or remarking the DSCP field of IP packets. The entries of this table may be referenced by a diffServActionSpecific attribute.")
_DiffServDscpMarkActEntry_Object = MibTableRow
diffServDscpMarkActEntry = _DiffServDscpMarkActEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 3, 1)
)
diffServDscpMarkActEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServDscpMarkActDscp"),
)
if mibBuilder.loadTexts:
    diffServDscpMarkActEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServDscpMarkActEntry.setDescription("An entry in the DSCP mark action table that describes a single DSCP used for marking.")
_DiffServDscpMarkActDscp_Type = Dscp
_DiffServDscpMarkActDscp_Object = MibTableColumn
diffServDscpMarkActDscp = _DiffServDscpMarkActDscp_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 3, 1, 1),
    _DiffServDscpMarkActDscp_Type()
)
diffServDscpMarkActDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServDscpMarkActDscp.setStatus("current")
if mibBuilder.loadTexts:
    diffServDscpMarkActDscp.setDescription("The DSCP that this Action will store into the DSCP field of the subject. It is quite possible that the only packets subject to this Action are already marked with this DSCP. Note also that Differentiated Services processing may result in packet being marked on both ingress to a network and on egress from it, and that ingress and egress can occur in the same router.")
_DiffServCountActNextFree_Type = IndexIntegerNextFree
_DiffServCountActNextFree_Object = MibScalar
diffServCountActNextFree = _DiffServCountActNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 4),
    _DiffServCountActNextFree_Type()
)
diffServCountActNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServCountActNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActNextFree.setDescription("This object contains an unused value for diffServCountActId, or a zero to indicate that none exist.")
_DiffServCountActTable_Object = MibTable
diffServCountActTable = _DiffServCountActTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5)
)
if mibBuilder.loadTexts:
    diffServCountActTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActTable.setDescription("This table contains counters for all the traffic passing through an action element.")
_DiffServCountActEntry_Object = MibTableRow
diffServCountActEntry = _DiffServCountActEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5, 1)
)
diffServCountActEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServCountActId"),
)
if mibBuilder.loadTexts:
    diffServCountActEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActEntry.setDescription("An entry in the count action table describes a single set of traffic counters.")
_DiffServCountActId_Type = IndexInteger
_DiffServCountActId_Object = MibTableColumn
diffServCountActId = _DiffServCountActId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5, 1, 1),
    _DiffServCountActId_Type()
)
diffServCountActId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServCountActId.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActId.setDescription("An index that enumerates the Count Action entries. Managers obtain new values for row creation in this table by reading diffServCountActNextFree.")
_DiffServCountActOctets_Type = Counter64
_DiffServCountActOctets_Object = MibTableColumn
diffServCountActOctets = _DiffServCountActOctets_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5, 1, 2),
    _DiffServCountActOctets_Type()
)
diffServCountActOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServCountActOctets.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActOctets.setDescription("The number of octets at the Action data path element. Discontinuities in the value of this counter can occur at re- initialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_DiffServCountActPkts_Type = Counter64
_DiffServCountActPkts_Object = MibTableColumn
diffServCountActPkts = _DiffServCountActPkts_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5, 1, 3),
    _DiffServCountActPkts_Type()
)
diffServCountActPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServCountActPkts.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActPkts.setDescription("The number of packets at the Action data path element. Discontinuities in the value of this counter can occur at re- initialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")


class _DiffServCountActStorage_Type(StorageType):
    """Custom type diffServCountActStorage based on StorageType"""
    defaultValue = 3


_DiffServCountActStorage_Type.__name__ = "StorageType"
_DiffServCountActStorage_Object = MibTableColumn
diffServCountActStorage = _DiffServCountActStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5, 1, 4),
    _DiffServCountActStorage_Type()
)
diffServCountActStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServCountActStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServCountActStatus_Type = RowStatus
_DiffServCountActStatus_Object = MibTableColumn
diffServCountActStatus = _DiffServCountActStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 5, 5, 1, 5),
    _DiffServCountActStatus_Type()
)
diffServCountActStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServCountActStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServCountActStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServAlgDrop_ObjectIdentity = ObjectIdentity
diffServAlgDrop = _DiffServAlgDrop_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 6)
)
_DiffServAlgDropNextFree_Type = IndexIntegerNextFree
_DiffServAlgDropNextFree_Object = MibScalar
diffServAlgDropNextFree = _DiffServAlgDropNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 1),
    _DiffServAlgDropNextFree_Type()
)
diffServAlgDropNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServAlgDropNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropNextFree.setDescription("This object contains an unused value for diffServAlgDropId, or a zero to indicate that none exist.")
_DiffServAlgDropTable_Object = MibTable
diffServAlgDropTable = _DiffServAlgDropTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2)
)
if mibBuilder.loadTexts:
    diffServAlgDropTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropTable.setDescription("The algorithmic drop table contains entries describing an element that drops packets according to some algorithm.")
_DiffServAlgDropEntry_Object = MibTableRow
diffServAlgDropEntry = _DiffServAlgDropEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1)
)
diffServAlgDropEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServAlgDropId"),
)
if mibBuilder.loadTexts:
    diffServAlgDropEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropEntry.setDescription("An entry describes a process that drops packets according to some algorithm. Further details of the algorithm type are to be found in diffServAlgDropType and with more detail parameter entry pointed to by diffServAlgDropSpecific when necessary.")
_DiffServAlgDropId_Type = IndexInteger
_DiffServAlgDropId_Object = MibTableColumn
diffServAlgDropId = _DiffServAlgDropId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 1),
    _DiffServAlgDropId_Type()
)
diffServAlgDropId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServAlgDropId.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropId.setDescription("An index that enumerates the Algorithmic Dropper entries. Managers obtain new values for row creation in this table by reading diffServAlgDropNextFree.")


class _DiffServAlgDropType_Type(Integer32):
    """Custom type diffServAlgDropType based on Integer32"""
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
        *(("other", 1),
          ("tailDrop", 2),
          ("headDrop", 3),
          ("randomDrop", 4),
          ("alwaysDrop", 5))
    )


_DiffServAlgDropType_Type.__name__ = "Integer32"
_DiffServAlgDropType_Object = MibTableColumn
diffServAlgDropType = _DiffServAlgDropType_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 2),
    _DiffServAlgDropType_Type()
)
diffServAlgDropType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropType.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropType.setDescription("The type of algorithm used by this dropper. The value other(1) requires further specification in some other MIB module. In the tailDrop(2) algorithm, diffServAlgDropQThreshold represents the maximum depth of the queue, pointed to by diffServAlgDropQMeasure, beyond which all newly arriving packets will be dropped. In the headDrop(3) algorithm, if a packet arrives when the current depth of the queue, pointed to by diffServAlgDropQMeasure, is at diffServAlgDropQThreshold, packets currently at the head of the queue are dropped to make room for the new packet to be enqueued at the tail of the queue. In the randomDrop(4) algorithm, on packet arrival, an Active Queue Management algorithm is executed which may randomly drop a packet. This algorithm may be proprietary, and it may drop either the arriving packet or another packet in the queue. diffServAlgDropSpecific points to a diffServRandomDropEntry that describes the algorithm. For this algorithm, diffServAlgDropQThreshold is understood to be the absolute maximum size of the queue and additional parameters are described in diffServRandomDropTable. The alwaysDrop(5) algorithm is as its name specifies; always drop. In this case, the other configuration values in this Entry are not meaningful; There is no useful 'next' processing step, there is no queue, and parameters describing the queue are not useful. Therefore, diffServAlgDropNext, diffServAlgDropMeasure, and diffServAlgDropSpecific are all zeroDotZero.")
_DiffServAlgDropNext_Type = RowPointer
_DiffServAlgDropNext_Object = MibTableColumn
diffServAlgDropNext = _DiffServAlgDropNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 3),
    _DiffServAlgDropNext_Type()
)
diffServAlgDropNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropNext.setDescription("This selects the next Differentiated Services Functional Data Path Element to handle traffic for this data path. This RowPointer should point to an instance of one of: diffServClfrEntry diffServMeterEntry diffServActionEntry diffServQEntry A value of zeroDotZero in this attribute indicates no further Differentiated Services treatment is performed on traffic of this data path. The use of zeroDotZero is the normal usage for the last functional data path element of the current data path. When diffServAlgDropType is alwaysDrop(5), this object is ignored. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServAlgDropQMeasure_Type = RowPointer
_DiffServAlgDropQMeasure_Object = MibTableColumn
diffServAlgDropQMeasure = _DiffServAlgDropQMeasure_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 4),
    _DiffServAlgDropQMeasure_Type()
)
diffServAlgDropQMeasure.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropQMeasure.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropQMeasure.setDescription("Points to an entry in the diffServQTable to indicate the queue that a drop algorithm is to monitor when deciding whether to drop a packet. If the row pointed to does not exist, the algorithmic dropper element is considered inactive. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")


class _DiffServAlgDropQThreshold_Type(Unsigned32):
    """Custom type diffServAlgDropQThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServAlgDropQThreshold_Type.__name__ = "Unsigned32"
_DiffServAlgDropQThreshold_Object = MibTableColumn
diffServAlgDropQThreshold = _DiffServAlgDropQThreshold_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 5),
    _DiffServAlgDropQThreshold_Type()
)
diffServAlgDropQThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropQThreshold.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropQThreshold.setUnits("Bytes")
if mibBuilder.loadTexts:
    diffServAlgDropQThreshold.setDescription("A threshold on the depth in bytes of the queue being measured at which a trigger is generated to the dropping algorithm, unless diffServAlgDropType is alwaysDrop(5) where this object is ignored. For the tailDrop(2) or headDrop(3) algorithms, this represents the depth of the queue, pointed to by diffServAlgDropQMeasure, at which the drop action will take place. Other algorithms will need to define their own semantics for this threshold.")
_DiffServAlgDropSpecific_Type = RowPointer
_DiffServAlgDropSpecific_Object = MibTableColumn
diffServAlgDropSpecific = _DiffServAlgDropSpecific_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 6),
    _DiffServAlgDropSpecific_Type()
)
diffServAlgDropSpecific.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropSpecific.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropSpecific.setDescription("Points to a table entry that provides further detail regarding a drop algorithm. Entries with diffServAlgDropType equal to other(1) may have this point to a table defined in another MIB module. Entries with diffServAlgDropType equal to randomDrop(4) must have this point to an entry in diffServRandomDropTable. For all other algorithms specified in this MIB, this should take the value zeroDotZero. The diffServAlgDropType is authoritative for the type of the drop algorithm and the specific parameters for the drop algorithm needs to be evaluated based on the diffServAlgDropType. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServAlgDropOctets_Type = Counter64
_DiffServAlgDropOctets_Object = MibTableColumn
diffServAlgDropOctets = _DiffServAlgDropOctets_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 7),
    _DiffServAlgDropOctets_Type()
)
diffServAlgDropOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServAlgDropOctets.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropOctets.setDescription("The number of octets that have been deterministically dropped by this drop process. Discontinuities in the value of this counter can occur at re- initialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_DiffServAlgDropPkts_Type = Counter64
_DiffServAlgDropPkts_Object = MibTableColumn
diffServAlgDropPkts = _DiffServAlgDropPkts_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 8),
    _DiffServAlgDropPkts_Type()
)
diffServAlgDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServAlgDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropPkts.setDescription("The number of packets that have been deterministically dropped by this drop process. Discontinuities in the value of this counter can occur at re- initialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_DiffServAlgRandomDropOctets_Type = Counter64
_DiffServAlgRandomDropOctets_Object = MibTableColumn
diffServAlgRandomDropOctets = _DiffServAlgRandomDropOctets_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 9),
    _DiffServAlgRandomDropOctets_Type()
)
diffServAlgRandomDropOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServAlgRandomDropOctets.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgRandomDropOctets.setDescription("The number of octets that have been randomly dropped by this drop process. This counter applies, therefore, only to random droppers. Discontinuities in the value of this counter can occur at re- initialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_DiffServAlgRandomDropPkts_Type = Counter64
_DiffServAlgRandomDropPkts_Object = MibTableColumn
diffServAlgRandomDropPkts = _DiffServAlgRandomDropPkts_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 10),
    _DiffServAlgRandomDropPkts_Type()
)
diffServAlgRandomDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServAlgRandomDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgRandomDropPkts.setDescription("The number of packets that have been randomly dropped by this drop process. This counter applies, therefore, only to random droppers. Discontinuities in the value of this counter can occur at re- initialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")


class _DiffServAlgDropStorage_Type(StorageType):
    """Custom type diffServAlgDropStorage based on StorageType"""
    defaultValue = 3


_DiffServAlgDropStorage_Type.__name__ = "StorageType"
_DiffServAlgDropStorage_Object = MibTableColumn
diffServAlgDropStorage = _DiffServAlgDropStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 11),
    _DiffServAlgDropStorage_Type()
)
diffServAlgDropStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServAlgDropStatus_Type = RowStatus
_DiffServAlgDropStatus_Object = MibTableColumn
diffServAlgDropStatus = _DiffServAlgDropStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 2, 1, 12),
    _DiffServAlgDropStatus_Type()
)
diffServAlgDropStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServAlgDropStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServAlgDropStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServRandomDropNextFree_Type = IndexIntegerNextFree
_DiffServRandomDropNextFree_Object = MibScalar
diffServRandomDropNextFree = _DiffServRandomDropNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 3),
    _DiffServRandomDropNextFree_Type()
)
diffServRandomDropNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServRandomDropNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropNextFree.setDescription("This object contains an unused value for diffServRandomDropId, or a zero to indicate that none exist.")
_DiffServRandomDropTable_Object = MibTable
diffServRandomDropTable = _DiffServRandomDropTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4)
)
if mibBuilder.loadTexts:
    diffServRandomDropTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropTable.setDescription("The random drop table contains entries describing a process that drops packets randomly. Entries in this table are pointed to by diffServAlgDropSpecific.")
_DiffServRandomDropEntry_Object = MibTableRow
diffServRandomDropEntry = _DiffServRandomDropEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1)
)
diffServRandomDropEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServRandomDropId"),
)
if mibBuilder.loadTexts:
    diffServRandomDropEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropEntry.setDescription("An entry describes a process that drops packets according to a random algorithm.")
_DiffServRandomDropId_Type = IndexInteger
_DiffServRandomDropId_Object = MibTableColumn
diffServRandomDropId = _DiffServRandomDropId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 1),
    _DiffServRandomDropId_Type()
)
diffServRandomDropId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServRandomDropId.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropId.setDescription("An index that enumerates the Random Drop entries. Managers obtain new values for row creation in this table by reading diffServRandomDropNextFree.")


class _DiffServRandomDropMinThreshBytes_Type(Unsigned32):
    """Custom type diffServRandomDropMinThreshBytes based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServRandomDropMinThreshBytes_Type.__name__ = "Unsigned32"
_DiffServRandomDropMinThreshBytes_Object = MibTableColumn
diffServRandomDropMinThreshBytes = _DiffServRandomDropMinThreshBytes_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 2),
    _DiffServRandomDropMinThreshBytes_Type()
)
diffServRandomDropMinThreshBytes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropMinThreshBytes.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropMinThreshBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    diffServRandomDropMinThreshBytes.setDescription("The average queue depth in bytes, beyond which traffic has a non-zero probability of being dropped. Changes in this variable may or may not be reflected in the reported value of diffServRandomDropMinThreshPkts.")


class _DiffServRandomDropMinThreshPkts_Type(Unsigned32):
    """Custom type diffServRandomDropMinThreshPkts based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServRandomDropMinThreshPkts_Type.__name__ = "Unsigned32"
_DiffServRandomDropMinThreshPkts_Object = MibTableColumn
diffServRandomDropMinThreshPkts = _DiffServRandomDropMinThreshPkts_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 3),
    _DiffServRandomDropMinThreshPkts_Type()
)
diffServRandomDropMinThreshPkts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropMinThreshPkts.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropMinThreshPkts.setUnits("packets")
if mibBuilder.loadTexts:
    diffServRandomDropMinThreshPkts.setDescription("The average queue depth in packets, beyond which traffic has a non-zero probability of being dropped. Changes in this variable may or may not be reflected in the reported value of diffServRandomDropMinThreshBytes.")


class _DiffServRandomDropMaxThreshBytes_Type(Unsigned32):
    """Custom type diffServRandomDropMaxThreshBytes based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServRandomDropMaxThreshBytes_Type.__name__ = "Unsigned32"
_DiffServRandomDropMaxThreshBytes_Object = MibTableColumn
diffServRandomDropMaxThreshBytes = _DiffServRandomDropMaxThreshBytes_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 4),
    _DiffServRandomDropMaxThreshBytes_Type()
)
diffServRandomDropMaxThreshBytes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropMaxThreshBytes.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropMaxThreshBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    diffServRandomDropMaxThreshBytes.setDescription("The average queue depth beyond which traffic has a probability indicated by diffServRandomDropProbMax of being dropped or marked. Note that this differs from the physical queue limit, which is stored in diffServAlgDropQThreshold. Changes in this variable may or may not be reflected in the reported value of diffServRandomDropMaxThreshPkts.")


class _DiffServRandomDropMaxThreshPkts_Type(Unsigned32):
    """Custom type diffServRandomDropMaxThreshPkts based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServRandomDropMaxThreshPkts_Type.__name__ = "Unsigned32"
_DiffServRandomDropMaxThreshPkts_Object = MibTableColumn
diffServRandomDropMaxThreshPkts = _DiffServRandomDropMaxThreshPkts_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 5),
    _DiffServRandomDropMaxThreshPkts_Type()
)
diffServRandomDropMaxThreshPkts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropMaxThreshPkts.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropMaxThreshPkts.setUnits("packets")
if mibBuilder.loadTexts:
    diffServRandomDropMaxThreshPkts.setDescription("The average queue depth beyond which traffic has a probability indicated by diffServRandomDropProbMax of being dropped or marked. Note that this differs from the physical queue limit, which is stored in diffServAlgDropQThreshold. Changes in this variable may or may not be reflected in the reported value of diffServRandomDropMaxThreshBytes.")


class _DiffServRandomDropProbMax_Type(Unsigned32):
    """Custom type diffServRandomDropProbMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_DiffServRandomDropProbMax_Type.__name__ = "Unsigned32"
_DiffServRandomDropProbMax_Object = MibTableColumn
diffServRandomDropProbMax = _DiffServRandomDropProbMax_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 6),
    _DiffServRandomDropProbMax_Type()
)
diffServRandomDropProbMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropProbMax.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropProbMax.setDescription("The worst case random drop probability, expressed in drops per thousand packets. For example, if in the worst case every arriving packet may be dropped (100%) for a period, this has the value 1000. Alternatively, if in the worst case only one percent (1%) of traffic may be dropped, it has the value 10.")


class _DiffServRandomDropWeight_Type(Unsigned32):
    """Custom type diffServRandomDropWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_DiffServRandomDropWeight_Type.__name__ = "Unsigned32"
_DiffServRandomDropWeight_Object = MibTableColumn
diffServRandomDropWeight = _DiffServRandomDropWeight_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 7),
    _DiffServRandomDropWeight_Type()
)
diffServRandomDropWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropWeight.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropWeight.setDescription("The weighting of past history in affecting the Exponentially Weighted Moving Average function that calculates the current average queue depth. The equation uses diffServRandomDropWeight/65536 as the coefficient for the new sample in the equation, and (65536 - diffServRandomDropWeight)/65536 as the coefficient of the old value. Implementations may limit the values of diffServRandomDropWeight to a subset of the possible range of values, such as powers of two. Doing this would facilitate implementation of the Exponentially Weighted Moving Average using shift instructions or registers.")


class _DiffServRandomDropSamplingRate_Type(Unsigned32):
    """Custom type diffServRandomDropSamplingRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_DiffServRandomDropSamplingRate_Type.__name__ = "Unsigned32"
_DiffServRandomDropSamplingRate_Object = MibTableColumn
diffServRandomDropSamplingRate = _DiffServRandomDropSamplingRate_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 8),
    _DiffServRandomDropSamplingRate_Type()
)
diffServRandomDropSamplingRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropSamplingRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropSamplingRate.setDescription("The number of times per second the queue is sampled for queue average calculation. A value of zero is used to mean that the queue is sampled approximately each time a packet is enqueued (or dequeued).")


class _DiffServRandomDropStorage_Type(StorageType):
    """Custom type diffServRandomDropStorage based on StorageType"""
    defaultValue = 3


_DiffServRandomDropStorage_Type.__name__ = "StorageType"
_DiffServRandomDropStorage_Object = MibTableColumn
diffServRandomDropStorage = _DiffServRandomDropStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 9),
    _DiffServRandomDropStorage_Type()
)
diffServRandomDropStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServRandomDropStatus_Type = RowStatus
_DiffServRandomDropStatus_Object = MibTableColumn
diffServRandomDropStatus = _DiffServRandomDropStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 6, 4, 1, 10),
    _DiffServRandomDropStatus_Type()
)
diffServRandomDropStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServRandomDropStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServRandomDropStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServQueue_ObjectIdentity = ObjectIdentity
diffServQueue = _DiffServQueue_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 7)
)
_DiffServQNextFree_Type = IndexIntegerNextFree
_DiffServQNextFree_Object = MibScalar
diffServQNextFree = _DiffServQNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 1),
    _DiffServQNextFree_Type()
)
diffServQNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServQNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServQNextFree.setDescription("This object contains an unused value for diffServQId, or a zero to indicate that none exist.")
_DiffServQTable_Object = MibTable
diffServQTable = _DiffServQTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2)
)
if mibBuilder.loadTexts:
    diffServQTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServQTable.setDescription("The Queue Table enumerates the individual queues. Note that the MIB models queuing systems as composed of individual queues, one per class of traffic, even though they may in fact be structured as classes of traffic scheduled using a common calendar queue, or in other ways.")
_DiffServQEntry_Object = MibTableRow
diffServQEntry = _DiffServQEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1)
)
diffServQEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServQId"),
)
if mibBuilder.loadTexts:
    diffServQEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServQEntry.setDescription("An entry in the Queue Table describes a single queue or class of traffic.")
_DiffServQId_Type = IndexInteger
_DiffServQId_Object = MibTableColumn
diffServQId = _DiffServQId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1, 1),
    _DiffServQId_Type()
)
diffServQId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServQId.setStatus("current")
if mibBuilder.loadTexts:
    diffServQId.setDescription("An index that enumerates the Queue entries. Managers obtain new values for row creation in this table by reading diffServQNextFree.")
_DiffServQNext_Type = RowPointer
_DiffServQNext_Object = MibTableColumn
diffServQNext = _DiffServQNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1, 2),
    _DiffServQNext_Type()
)
diffServQNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServQNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServQNext.setDescription("This selects the next Differentiated Services Scheduler. The RowPointer must point to a diffServSchedulerEntry. A value of zeroDotZero in this attribute indicates an incomplete diffServQEntry instance. In such a case, the entry has no operational effect, since it has no parameters to give it meaning. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServQMinRate_Type = RowPointer
_DiffServQMinRate_Object = MibTableColumn
diffServQMinRate = _DiffServQMinRate_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1, 3),
    _DiffServQMinRate_Type()
)
diffServQMinRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServQMinRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServQMinRate.setDescription("This RowPointer indicates the diffServMinRateEntry that the scheduler, pointed to by diffServQNext, should use to service this queue. If the row pointed to is zeroDotZero, the minimum rate and priority is unspecified. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServQMaxRate_Type = RowPointer
_DiffServQMaxRate_Object = MibTableColumn
diffServQMaxRate = _DiffServQMaxRate_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1, 4),
    _DiffServQMaxRate_Type()
)
diffServQMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServQMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServQMaxRate.setDescription("This RowPointer indicates the diffServMaxRateEntry that the scheduler, pointed to by diffServQNext, should use to service this queue. If the row pointed to is zeroDotZero, the maximum rate is the line speed of the interface. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")


class _DiffServQStorage_Type(StorageType):
    """Custom type diffServQStorage based on StorageType"""
    defaultValue = 3


_DiffServQStorage_Type.__name__ = "StorageType"
_DiffServQStorage_Object = MibTableColumn
diffServQStorage = _DiffServQStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1, 5),
    _DiffServQStorage_Type()
)
diffServQStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServQStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServQStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServQStatus_Type = RowStatus
_DiffServQStatus_Object = MibTableColumn
diffServQStatus = _DiffServQStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 7, 2, 1, 6),
    _DiffServQStatus_Type()
)
diffServQStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServQStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServQStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServScheduler_ObjectIdentity = ObjectIdentity
diffServScheduler = _DiffServScheduler_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 1, 8)
)
_DiffServSchedulerNextFree_Type = IndexIntegerNextFree
_DiffServSchedulerNextFree_Object = MibScalar
diffServSchedulerNextFree = _DiffServSchedulerNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 1),
    _DiffServSchedulerNextFree_Type()
)
diffServSchedulerNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServSchedulerNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerNextFree.setDescription("This object contains an unused value for diffServSchedulerId, or a zero to indicate that none exist.")
_DiffServSchedulerTable_Object = MibTable
diffServSchedulerTable = _DiffServSchedulerTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2)
)
if mibBuilder.loadTexts:
    diffServSchedulerTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerTable.setDescription("The Scheduler Table enumerates packet schedulers. Multiple scheduling algorithms can be used on a given data path, with each algorithm described by one diffServSchedulerEntry.")
_DiffServSchedulerEntry_Object = MibTableRow
diffServSchedulerEntry = _DiffServSchedulerEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1)
)
diffServSchedulerEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServSchedulerId"),
)
if mibBuilder.loadTexts:
    diffServSchedulerEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerEntry.setDescription("An entry in the Scheduler Table describing a single instance of a scheduling algorithm.")
_DiffServSchedulerId_Type = IndexInteger
_DiffServSchedulerId_Object = MibTableColumn
diffServSchedulerId = _DiffServSchedulerId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 1),
    _DiffServSchedulerId_Type()
)
diffServSchedulerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServSchedulerId.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerId.setDescription("An index that enumerates the Scheduler entries. Managers obtain new values for row creation in this table by reading diffServSchedulerNextFree.")


class _DiffServSchedulerNext_Type(RowPointer):
    """Custom type diffServSchedulerNext based on RowPointer"""
    defaultValue = (0, 0)


_DiffServSchedulerNext_Type.__name__ = "RowPointer"
_DiffServSchedulerNext_Object = MibTableColumn
diffServSchedulerNext = _DiffServSchedulerNext_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 2),
    _DiffServSchedulerNext_Type()
)
diffServSchedulerNext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServSchedulerNext.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerNext.setDescription("This selects the next Differentiated Services Functional Data Path Element to handle traffic for this data path. This normally is null (zeroDotZero), or points to a diffServSchedulerEntry or a diffServQEntry. However, this RowPointer may also point to an instance of: diffServClfrEntry, diffServMeterEntry, diffServActionEntry, diffServAlgDropEntry. It would point another diffServSchedulerEntry when implementing multiple scheduler methods for the same data path, such as having one set of queues scheduled by WRR and that group participating in a priority scheduling system in which other queues compete with it in that way. It might also point to a second scheduler in a hierarchical scheduling system. If the row pointed to is zeroDotZero, no further Differentiated Services treatment is performed on traffic of this data path. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")
_DiffServSchedulerMethod_Type = AutonomousType
_DiffServSchedulerMethod_Object = MibTableColumn
diffServSchedulerMethod = _DiffServSchedulerMethod_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 3),
    _DiffServSchedulerMethod_Type()
)
diffServSchedulerMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServSchedulerMethod.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerMethod.setDescription("The scheduling algorithm used by this Scheduler. zeroDotZero indicates that this is unknown. Standard values for generic algorithms: diffServSchedulerPriority, diffServSchedulerWRR, and diffServSchedulerWFQ are specified in this MIB; additional values may be further specified in other MIBs.")


class _DiffServSchedulerMinRate_Type(RowPointer):
    """Custom type diffServSchedulerMinRate based on RowPointer"""
    defaultValue = (0, 0)


_DiffServSchedulerMinRate_Type.__name__ = "RowPointer"
_DiffServSchedulerMinRate_Object = MibTableColumn
diffServSchedulerMinRate = _DiffServSchedulerMinRate_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 4),
    _DiffServSchedulerMinRate_Type()
)
diffServSchedulerMinRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServSchedulerMinRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerMinRate.setDescription("This RowPointer indicates the entry in diffServMinRateTable which indicates the priority or minimum output rate from this scheduler. This attribute is used only when there is more than one level of scheduler. When it has the value zeroDotZero, it indicates that no minimum rate or priority is imposed. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")


class _DiffServSchedulerMaxRate_Type(RowPointer):
    """Custom type diffServSchedulerMaxRate based on RowPointer"""
    defaultValue = (0, 0)


_DiffServSchedulerMaxRate_Type.__name__ = "RowPointer"
_DiffServSchedulerMaxRate_Object = MibTableColumn
diffServSchedulerMaxRate = _DiffServSchedulerMaxRate_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 5),
    _DiffServSchedulerMaxRate_Type()
)
diffServSchedulerMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServSchedulerMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerMaxRate.setDescription("This RowPointer indicates the entry in diffServMaxRateTable which indicates the maximum output rate from this scheduler. When more than one maximum rate applies (eg, when a multi-rate shaper is in view), it points to the first of those rate entries. This attribute is used only when there is more than one level of scheduler. When it has the value zeroDotZero, it indicates that no maximum rate is imposed. Setting this to point to a target that does not exist results in an inconsistentValue error. If the row pointed to is removed or becomes inactive by other means, the treatment is as if this attribute contains a value of zeroDotZero.")


class _DiffServSchedulerStorage_Type(StorageType):
    """Custom type diffServSchedulerStorage based on StorageType"""
    defaultValue = 3


_DiffServSchedulerStorage_Type.__name__ = "StorageType"
_DiffServSchedulerStorage_Object = MibTableColumn
diffServSchedulerStorage = _DiffServSchedulerStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 6),
    _DiffServSchedulerStorage_Type()
)
diffServSchedulerStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServSchedulerStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServSchedulerStatus_Type = RowStatus
_DiffServSchedulerStatus_Object = MibTableColumn
diffServSchedulerStatus = _DiffServSchedulerStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 2, 1, 7),
    _DiffServSchedulerStatus_Type()
)
diffServSchedulerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServSchedulerStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServMinRateNextFree_Type = IndexIntegerNextFree
_DiffServMinRateNextFree_Object = MibScalar
diffServMinRateNextFree = _DiffServMinRateNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 3),
    _DiffServMinRateNextFree_Type()
)
diffServMinRateNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServMinRateNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateNextFree.setDescription("This object contains an unused value for diffServMinRateId, or a zero to indicate that none exist.")
_DiffServMinRateTable_Object = MibTable
diffServMinRateTable = _DiffServMinRateTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4)
)
if mibBuilder.loadTexts:
    diffServMinRateTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateTable.setDescription("The Minimum Rate Parameters Table enumerates individual sets of scheduling parameter that can be used/reused by Queues and Schedulers.")
_DiffServMinRateEntry_Object = MibTableRow
diffServMinRateEntry = _DiffServMinRateEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1)
)
diffServMinRateEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServMinRateId"),
)
if mibBuilder.loadTexts:
    diffServMinRateEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateEntry.setDescription("An entry in the Minimum Rate Parameters Table describes a single set of scheduling parameters for use by one or more queues or schedulers.")
_DiffServMinRateId_Type = IndexInteger
_DiffServMinRateId_Object = MibTableColumn
diffServMinRateId = _DiffServMinRateId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1, 1),
    _DiffServMinRateId_Type()
)
diffServMinRateId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServMinRateId.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateId.setDescription("An index that enumerates the Scheduler Parameter entries. Managers obtain new values for row creation in this table by reading diffServMinRateNextFree.")


class _DiffServMinRatePriority_Type(Unsigned32):
    """Custom type diffServMinRatePriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServMinRatePriority_Type.__name__ = "Unsigned32"
_DiffServMinRatePriority_Object = MibTableColumn
diffServMinRatePriority = _DiffServMinRatePriority_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1, 2),
    _DiffServMinRatePriority_Type()
)
diffServMinRatePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMinRatePriority.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRatePriority.setDescription("The priority of this input to the associated scheduler, relative to the scheduler's other inputs. A queue or scheduler with a larger numeric value will be served before another with a smaller numeric value.")


class _DiffServMinRateAbsolute_Type(Unsigned32):
    """Custom type diffServMinRateAbsolute based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServMinRateAbsolute_Type.__name__ = "Unsigned32"
_DiffServMinRateAbsolute_Object = MibTableColumn
diffServMinRateAbsolute = _DiffServMinRateAbsolute_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1, 3),
    _DiffServMinRateAbsolute_Type()
)
diffServMinRateAbsolute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMinRateAbsolute.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateAbsolute.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    diffServMinRateAbsolute.setReference("ifSpeed, ifHighSpeed, Interface MIB, RFC 2863")
if mibBuilder.loadTexts:
    diffServMinRateAbsolute.setDescription("The minimum absolute rate, in kilobits/sec, that a downstream scheduler element should allocate to this queue. If the value is zero, then there is effectively no minimum rate guarantee. If the value is non-zero, the scheduler will assure the servicing of this queue to at least this rate. Note that this attribute value and that of diffServMinRateRelative are coupled: changes to one will affect the value of the other. They are linked by the following equation, in that setting one will change the other: diffServMinRateRelative = (diffServMinRateAbsolute*1000000)/ifSpeed or, if appropriate: diffServMinRateRelative = diffServMinRateAbsolute/ifHighSpeed")


class _DiffServMinRateRelative_Type(Unsigned32):
    """Custom type diffServMinRateRelative based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServMinRateRelative_Type.__name__ = "Unsigned32"
_DiffServMinRateRelative_Object = MibTableColumn
diffServMinRateRelative = _DiffServMinRateRelative_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1, 4),
    _DiffServMinRateRelative_Type()
)
diffServMinRateRelative.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMinRateRelative.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateRelative.setReference("ifSpeed, ifHighSpeed, Interface MIB, RFC 2863")
if mibBuilder.loadTexts:
    diffServMinRateRelative.setDescription("The minimum rate that a downstream scheduler element should allocate to this queue, relative to the maximum rate of the interface as reported by ifSpeed or ifHighSpeed, in units of 1/1000 of 1. If the value is zero, then there is effectively no minimum rate guarantee. If the value is non-zero, the scheduler will assure the servicing of this queue to at least this rate. Note that this attribute value and that of diffServMinRateAbsolute are coupled: changes to one will affect the value of the other. They are linked by the following equation, in that setting one will change the other: diffServMinRateRelative = (diffServMinRateAbsolute*1000000)/ifSpeed or, if appropriate: diffServMinRateRelative = diffServMinRateAbsolute/ifHighSpeed")


class _DiffServMinRateStorage_Type(StorageType):
    """Custom type diffServMinRateStorage based on StorageType"""
    defaultValue = 3


_DiffServMinRateStorage_Type.__name__ = "StorageType"
_DiffServMinRateStorage_Object = MibTableColumn
diffServMinRateStorage = _DiffServMinRateStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1, 5),
    _DiffServMinRateStorage_Type()
)
diffServMinRateStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMinRateStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServMinRateStatus_Type = RowStatus
_DiffServMinRateStatus_Object = MibTableColumn
diffServMinRateStatus = _DiffServMinRateStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 4, 1, 6),
    _DiffServMinRateStatus_Type()
)
diffServMinRateStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMinRateStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServMinRateStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServMaxRateNextFree_Type = IndexIntegerNextFree
_DiffServMaxRateNextFree_Object = MibScalar
diffServMaxRateNextFree = _DiffServMaxRateNextFree_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 5),
    _DiffServMaxRateNextFree_Type()
)
diffServMaxRateNextFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diffServMaxRateNextFree.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateNextFree.setDescription("This object contains an unused value for diffServMaxRateId, or a zero to indicate that none exist.")
_DiffServMaxRateTable_Object = MibTable
diffServMaxRateTable = _DiffServMaxRateTable_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6)
)
if mibBuilder.loadTexts:
    diffServMaxRateTable.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateTable.setDescription("The Maximum Rate Parameter Table enumerates individual sets of scheduling parameter that can be used/reused by Queues and Schedulers.")
_DiffServMaxRateEntry_Object = MibTableRow
diffServMaxRateEntry = _DiffServMaxRateEntry_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1)
)
diffServMaxRateEntry.setIndexNames(
    (0, "DIFFSERV-MIB", "diffServMaxRateId"),
    (0, "DIFFSERV-MIB", "diffServMaxRateLevel"),
)
if mibBuilder.loadTexts:
    diffServMaxRateEntry.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateEntry.setDescription("An entry in the Maximum Rate Parameter Table describes a single set of scheduling parameters for use by one or more queues or schedulers.")
_DiffServMaxRateId_Type = IndexInteger
_DiffServMaxRateId_Object = MibTableColumn
diffServMaxRateId = _DiffServMaxRateId_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 1),
    _DiffServMaxRateId_Type()
)
diffServMaxRateId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServMaxRateId.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateId.setDescription("An index that enumerates the Maximum Rate Parameter entries. Managers obtain new values for row creation in this table by reading diffServMaxRateNextFree.")


class _DiffServMaxRateLevel_Type(Unsigned32):
    """Custom type diffServMaxRateLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_DiffServMaxRateLevel_Type.__name__ = "Unsigned32"
_DiffServMaxRateLevel_Object = MibTableColumn
diffServMaxRateLevel = _DiffServMaxRateLevel_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 2),
    _DiffServMaxRateLevel_Type()
)
diffServMaxRateLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    diffServMaxRateLevel.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateLevel.setDescription("An index that indicates which level of a multi-rate shaper is being given its parameters. A multi-rate shaper has some number of rate levels. Frame Relay's dual rate specification refers to a 'committed' and an 'excess' rate; ATM's dual rate specification refers to a 'mean' and a 'peak' rate. This table is generalized to support an arbitrary number of rates. The committed or mean rate is level 1, the peak rate (if any) is the highest level rate configured, and if there are other rates they are distributed in monotonically increasing order between them.")


class _DiffServMaxRateAbsolute_Type(Unsigned32):
    """Custom type diffServMaxRateAbsolute based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServMaxRateAbsolute_Type.__name__ = "Unsigned32"
_DiffServMaxRateAbsolute_Object = MibTableColumn
diffServMaxRateAbsolute = _DiffServMaxRateAbsolute_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 3),
    _DiffServMaxRateAbsolute_Type()
)
diffServMaxRateAbsolute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMaxRateAbsolute.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateAbsolute.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    diffServMaxRateAbsolute.setReference("ifSpeed, ifHighSpeed, Interface MIB, RFC 2863")
if mibBuilder.loadTexts:
    diffServMaxRateAbsolute.setDescription("The maximum rate in kilobits/sec that a downstream scheduler element should allocate to this queue. If the value is zero, then there is effectively no maximum rate limit and that the scheduler should attempt to be work conserving for this queue. If the value is non-zero, the scheduler will limit the servicing of this queue to, at most, this rate in a non-work-conserving manner. Note that this attribute value and that of diffServMaxRateRelative are coupled: changes to one will affect the value of the other. They are linked by the following equation, in that setting one will change the other: diffServMaxRateRelative = (diffServMaxRateAbsolute*1000000)/ifSpeed or, if appropriate: diffServMaxRateRelative = diffServMaxRateAbsolute/ifHighSpeed")


class _DiffServMaxRateRelative_Type(Unsigned32):
    """Custom type diffServMaxRateRelative based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DiffServMaxRateRelative_Type.__name__ = "Unsigned32"
_DiffServMaxRateRelative_Object = MibTableColumn
diffServMaxRateRelative = _DiffServMaxRateRelative_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 4),
    _DiffServMaxRateRelative_Type()
)
diffServMaxRateRelative.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMaxRateRelative.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateRelative.setReference("ifSpeed, ifHighSpeed, Interface MIB, RFC 2863")
if mibBuilder.loadTexts:
    diffServMaxRateRelative.setDescription("The maximum rate that a downstream scheduler element should allocate to this queue, relative to the maximum rate of the interface as reported by ifSpeed or ifHighSpeed, in units of 1/1000 of 1. If the value is zero, then there is effectively no maximum rate limit and the scheduler should attempt to be work conserving for this queue. If the value is non-zero, the scheduler will limit the servicing of this queue to, at most, this rate in a non-work-conserving manner. Note that this attribute value and that of diffServMaxRateAbsolute are coupled: changes to one will affect the value of the other. They are linked by the following equation, in that setting one will change the other: diffServMaxRateRelative = (diffServMaxRateAbsolute*1000000)/ifSpeed or, if appropriate: diffServMaxRateRelative = diffServMaxRateAbsolute/ifHighSpeed")
_DiffServMaxRateThreshold_Type = BurstSize
_DiffServMaxRateThreshold_Object = MibTableColumn
diffServMaxRateThreshold = _DiffServMaxRateThreshold_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 5),
    _DiffServMaxRateThreshold_Type()
)
diffServMaxRateThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMaxRateThreshold.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateThreshold.setUnits("Bytes")
if mibBuilder.loadTexts:
    diffServMaxRateThreshold.setReference("Adaptive rate Shaper, RFC 2963")
if mibBuilder.loadTexts:
    diffServMaxRateThreshold.setDescription("The number of bytes of queue depth at which the rate of a multi-rate scheduler will increase to the next output rate. In the last conceptual row for such a shaper, this threshold is ignored and by convention is zero.")


class _DiffServMaxRateStorage_Type(StorageType):
    """Custom type diffServMaxRateStorage based on StorageType"""
    defaultValue = 3


_DiffServMaxRateStorage_Type.__name__ = "StorageType"
_DiffServMaxRateStorage_Object = MibTableColumn
diffServMaxRateStorage = _DiffServMaxRateStorage_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 6),
    _DiffServMaxRateStorage_Type()
)
diffServMaxRateStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMaxRateStorage.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateStorage.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DiffServMaxRateStatus_Type = RowStatus
_DiffServMaxRateStatus_Object = MibTableColumn
diffServMaxRateStatus = _DiffServMaxRateStatus_Object(
    (1, 3, 6, 1, 2, 1, 97, 1, 8, 6, 1, 7),
    _DiffServMaxRateStatus_Type()
)
diffServMaxRateStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    diffServMaxRateStatus.setStatus("current")
if mibBuilder.loadTexts:
    diffServMaxRateStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time. Setting this variable to 'destroy' when the MIB contains one or more RowPointers pointing to it results in destruction being delayed until the row is no longer used.")
_DiffServMIBConformance_ObjectIdentity = ObjectIdentity
diffServMIBConformance = _DiffServMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 2)
)
_DiffServMIBCompliances_ObjectIdentity = ObjectIdentity
diffServMIBCompliances = _DiffServMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 2, 1)
)
_DiffServMIBGroups_ObjectIdentity = ObjectIdentity
diffServMIBGroups = _DiffServMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 2, 2)
)
_DiffServMIBAdmin_ObjectIdentity = ObjectIdentity
diffServMIBAdmin = _DiffServMIBAdmin_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3)
)
_DiffServTBMeters_ObjectIdentity = ObjectIdentity
diffServTBMeters = _DiffServTBMeters_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1)
)
_DiffServTBParamSimpleTokenBucket_ObjectIdentity = ObjectIdentity
diffServTBParamSimpleTokenBucket = _DiffServTBParamSimpleTokenBucket_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 1)
)
if mibBuilder.loadTexts:
    diffServTBParamSimpleTokenBucket.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamSimpleTokenBucket.setDescription("Two Parameter Token Bucket Meter as described in the Informal Differentiated Services Model section 5.2.3.")
_DiffServTBParamAvgRate_ObjectIdentity = ObjectIdentity
diffServTBParamAvgRate = _DiffServTBParamAvgRate_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 2)
)
if mibBuilder.loadTexts:
    diffServTBParamAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamAvgRate.setDescription("Average Rate Meter as described in the Informal Differentiated Services Model section 5.2.1.")
_DiffServTBParamSrTCMBlind_ObjectIdentity = ObjectIdentity
diffServTBParamSrTCMBlind = _DiffServTBParamSrTCMBlind_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 3)
)
if mibBuilder.loadTexts:
    diffServTBParamSrTCMBlind.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamSrTCMBlind.setReference("RFC 2697")
if mibBuilder.loadTexts:
    diffServTBParamSrTCMBlind.setDescription("Single Rate Three Color Marker Metering as defined by RFC 2697, in the `Color Blind' mode as described by the RFC.")
_DiffServTBParamSrTCMAware_ObjectIdentity = ObjectIdentity
diffServTBParamSrTCMAware = _DiffServTBParamSrTCMAware_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 4)
)
if mibBuilder.loadTexts:
    diffServTBParamSrTCMAware.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamSrTCMAware.setReference("RFC 2697")
if mibBuilder.loadTexts:
    diffServTBParamSrTCMAware.setDescription("Single Rate Three Color Marker Metering as defined by RFC 2697, in the `Color Aware' mode as described by the RFC.")
_DiffServTBParamTrTCMBlind_ObjectIdentity = ObjectIdentity
diffServTBParamTrTCMBlind = _DiffServTBParamTrTCMBlind_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 5)
)
if mibBuilder.loadTexts:
    diffServTBParamTrTCMBlind.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamTrTCMBlind.setReference("RFC 2698")
if mibBuilder.loadTexts:
    diffServTBParamTrTCMBlind.setDescription("Two Rate Three Color Marker Metering as defined by RFC 2698, in the `Color Blind' mode as described by the RFC.")
_DiffServTBParamTrTCMAware_ObjectIdentity = ObjectIdentity
diffServTBParamTrTCMAware = _DiffServTBParamTrTCMAware_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 6)
)
if mibBuilder.loadTexts:
    diffServTBParamTrTCMAware.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamTrTCMAware.setReference("RFC 2698")
if mibBuilder.loadTexts:
    diffServTBParamTrTCMAware.setDescription("Two Rate Three Color Marker Metering as defined by RFC 2698, in the `Color Aware' mode as described by the RFC.")
_DiffServTBParamTswTCM_ObjectIdentity = ObjectIdentity
diffServTBParamTswTCM = _DiffServTBParamTswTCM_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 1, 7)
)
if mibBuilder.loadTexts:
    diffServTBParamTswTCM.setStatus("current")
if mibBuilder.loadTexts:
    diffServTBParamTswTCM.setReference("RFC 2859")
if mibBuilder.loadTexts:
    diffServTBParamTswTCM.setDescription("Time Sliding Window Three Color Marker Metering as defined by RFC 2859.")
_DiffServSchedulers_ObjectIdentity = ObjectIdentity
diffServSchedulers = _DiffServSchedulers_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 2)
)
_DiffServSchedulerPriority_ObjectIdentity = ObjectIdentity
diffServSchedulerPriority = _DiffServSchedulerPriority_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 2, 1)
)
if mibBuilder.loadTexts:
    diffServSchedulerPriority.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerPriority.setDescription("For use with diffServSchedulerMethod to indicate the Priority scheduling method. This is defined as an algorithm in which the presence of data in a queue or set of queues absolutely precludes dequeue from another queue or set of queues of lower priority. Note that attributes from diffServMinRateEntry of the queues/schedulers feeding this scheduler are used when determining the next packet to schedule.")
_DiffServSchedulerWRR_ObjectIdentity = ObjectIdentity
diffServSchedulerWRR = _DiffServSchedulerWRR_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 2, 2)
)
if mibBuilder.loadTexts:
    diffServSchedulerWRR.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerWRR.setDescription("For use with diffServSchedulerMethod to indicate the Weighted Round Robin scheduling method, defined as any algorithm in which a set of queues are visited in a fixed order, and varying amounts of traffic are removed from each queue in turn to implement an average output rate by class. Notice attributes from diffServMinRateEntry of the queues/schedulers feeding this scheduler are used when determining the next packet to schedule.")
_DiffServSchedulerWFQ_ObjectIdentity = ObjectIdentity
diffServSchedulerWFQ = _DiffServSchedulerWFQ_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 97, 3, 2, 3)
)
if mibBuilder.loadTexts:
    diffServSchedulerWFQ.setStatus("current")
if mibBuilder.loadTexts:
    diffServSchedulerWFQ.setDescription("For use with diffServSchedulerMethod to indicate the Weighted Fair Queuing scheduling method, defined as any algorithm in which a set of queues are conceptually visited in some order, to implement an average output rate by class. Notice attributes from diffServMinRateEntry of the queues/schedulers feeding this scheduler are used when determining the next packet to schedule.")

# Managed Objects groups

diffServMIBDataPathGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 1)
)
diffServMIBDataPathGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServDataPathStart"),
        ("DIFFSERV-MIB", "diffServDataPathStorage"),
        ("DIFFSERV-MIB", "diffServDataPathStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBDataPathGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBDataPathGroup.setDescription("The Data Path Group defines the MIB Objects that describe a functional data path.")

diffServMIBClfrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 2)
)
diffServMIBClfrGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServClfrNextFree"),
        ("DIFFSERV-MIB", "diffServClfrStorage"),
        ("DIFFSERV-MIB", "diffServClfrStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBClfrGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBClfrGroup.setDescription("The Classifier Group defines the MIB Objects that describe the list the starts of individual classifiers.")

diffServMIBClfrElementGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 3)
)
diffServMIBClfrElementGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServClfrElementNextFree"),
        ("DIFFSERV-MIB", "diffServClfrElementPrecedence"),
        ("DIFFSERV-MIB", "diffServClfrElementNext"),
        ("DIFFSERV-MIB", "diffServClfrElementSpecific"),
        ("DIFFSERV-MIB", "diffServClfrElementStorage"),
        ("DIFFSERV-MIB", "diffServClfrElementStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBClfrElementGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBClfrElementGroup.setDescription("The Classifier Element Group defines the MIB Objects that describe the classifier elements that make up a generic classifier.")

diffServMIBMultiFieldClfrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 4)
)
diffServMIBMultiFieldClfrGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServMultiFieldClfrNextFree"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrAddrType"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrDstAddr"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrDstPrefixLength"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrFlowId"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrSrcAddr"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrSrcPrefixLength"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrDscp"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrProtocol"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrDstL4PortMin"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrDstL4PortMax"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrSrcL4PortMin"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrSrcL4PortMax"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrStorage"),
        ("DIFFSERV-MIB", "diffServMultiFieldClfrStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBMultiFieldClfrGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBMultiFieldClfrGroup.setDescription("The Multi-field Classifier Group defines the MIB Objects that describe a classifier element for matching on various fields of an IP and upper-layer protocol header.")

diffServMIBMeterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 5)
)
diffServMIBMeterGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServMeterNextFree"),
        ("DIFFSERV-MIB", "diffServMeterSucceedNext"),
        ("DIFFSERV-MIB", "diffServMeterFailNext"),
        ("DIFFSERV-MIB", "diffServMeterSpecific"),
        ("DIFFSERV-MIB", "diffServMeterStorage"),
        ("DIFFSERV-MIB", "diffServMeterStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBMeterGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBMeterGroup.setDescription("The Meter Group defines the objects used in describing a generic meter element.")

diffServMIBTBParamGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 6)
)
diffServMIBTBParamGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServTBParamNextFree"),
        ("DIFFSERV-MIB", "diffServTBParamType"),
        ("DIFFSERV-MIB", "diffServTBParamRate"),
        ("DIFFSERV-MIB", "diffServTBParamBurstSize"),
        ("DIFFSERV-MIB", "diffServTBParamInterval"),
        ("DIFFSERV-MIB", "diffServTBParamStorage"),
        ("DIFFSERV-MIB", "diffServTBParamStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBTBParamGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBTBParamGroup.setDescription("The Token-Bucket Meter Group defines the objects used in describing a token bucket meter element.")

diffServMIBActionGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 7)
)
diffServMIBActionGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServActionNextFree"),
        ("DIFFSERV-MIB", "diffServActionNext"),
        ("DIFFSERV-MIB", "diffServActionSpecific"),
        ("DIFFSERV-MIB", "diffServActionStorage"),
        ("DIFFSERV-MIB", "diffServActionInterface"),
        ("DIFFSERV-MIB", "diffServActionStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBActionGroup.setDescription("The Action Group defines the objects used in describing a generic action element.")

diffServMIBDscpMarkActGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 8)
)
diffServMIBDscpMarkActGroup.setObjects(
    ("DIFFSERV-MIB", "diffServDscpMarkActDscp")
)
if mibBuilder.loadTexts:
    diffServMIBDscpMarkActGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBDscpMarkActGroup.setDescription("The DSCP Mark Action Group defines the objects used in describing a DSCP Marking Action element.")

diffServMIBCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 9)
)
diffServMIBCounterGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServCountActOctets"),
        ("DIFFSERV-MIB", "diffServCountActPkts"),
        ("DIFFSERV-MIB", "diffServAlgDropOctets"),
        ("DIFFSERV-MIB", "diffServAlgDropPkts"),
        ("DIFFSERV-MIB", "diffServAlgRandomDropOctets"),
        ("DIFFSERV-MIB", "diffServAlgRandomDropPkts"),
        ("DIFFSERV-MIB", "diffServCountActStorage"),
        ("DIFFSERV-MIB", "diffServCountActStatus"),
        ("DIFFSERV-MIB", "diffServCountActNextFree"))
)
if mibBuilder.loadTexts:
    diffServMIBCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBCounterGroup.setDescription("A collection of objects providing information specific to packet-oriented network interfaces.")

diffServMIBAlgDropGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 10)
)
diffServMIBAlgDropGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServAlgDropNextFree"),
        ("DIFFSERV-MIB", "diffServAlgDropType"),
        ("DIFFSERV-MIB", "diffServAlgDropNext"),
        ("DIFFSERV-MIB", "diffServAlgDropQMeasure"),
        ("DIFFSERV-MIB", "diffServAlgDropQThreshold"),
        ("DIFFSERV-MIB", "diffServAlgDropSpecific"),
        ("DIFFSERV-MIB", "diffServAlgDropStorage"),
        ("DIFFSERV-MIB", "diffServAlgDropStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBAlgDropGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBAlgDropGroup.setDescription("The Algorithmic Drop Group contains the objects that describe algorithmic dropper operation and configuration.")

diffServMIBRandomDropGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 11)
)
diffServMIBRandomDropGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServRandomDropNextFree"),
        ("DIFFSERV-MIB", "diffServRandomDropMinThreshBytes"),
        ("DIFFSERV-MIB", "diffServRandomDropMinThreshPkts"),
        ("DIFFSERV-MIB", "diffServRandomDropMaxThreshBytes"),
        ("DIFFSERV-MIB", "diffServRandomDropMaxThreshPkts"),
        ("DIFFSERV-MIB", "diffServRandomDropProbMax"),
        ("DIFFSERV-MIB", "diffServRandomDropWeight"),
        ("DIFFSERV-MIB", "diffServRandomDropSamplingRate"),
        ("DIFFSERV-MIB", "diffServRandomDropStorage"),
        ("DIFFSERV-MIB", "diffServRandomDropStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBRandomDropGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBRandomDropGroup.setDescription("The Random Drop Group augments the Algorithmic Drop Group for random dropper operation and configuration.")

diffServMIBQGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 12)
)
diffServMIBQGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServQNextFree"),
        ("DIFFSERV-MIB", "diffServQNext"),
        ("DIFFSERV-MIB", "diffServQMinRate"),
        ("DIFFSERV-MIB", "diffServQMaxRate"),
        ("DIFFSERV-MIB", "diffServQStorage"),
        ("DIFFSERV-MIB", "diffServQStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBQGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBQGroup.setDescription("The Queue Group contains the objects that describe an interface's queues.")

diffServMIBSchedulerGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 13)
)
diffServMIBSchedulerGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServSchedulerNextFree"),
        ("DIFFSERV-MIB", "diffServSchedulerNext"),
        ("DIFFSERV-MIB", "diffServSchedulerMethod"),
        ("DIFFSERV-MIB", "diffServSchedulerMinRate"),
        ("DIFFSERV-MIB", "diffServSchedulerMaxRate"),
        ("DIFFSERV-MIB", "diffServSchedulerStorage"),
        ("DIFFSERV-MIB", "diffServSchedulerStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBSchedulerGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBSchedulerGroup.setDescription("The Scheduler Group contains the objects that describe packet schedulers on interfaces.")

diffServMIBMinRateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 14)
)
diffServMIBMinRateGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServMinRateNextFree"),
        ("DIFFSERV-MIB", "diffServMinRatePriority"),
        ("DIFFSERV-MIB", "diffServMinRateAbsolute"),
        ("DIFFSERV-MIB", "diffServMinRateRelative"),
        ("DIFFSERV-MIB", "diffServMinRateStorage"),
        ("DIFFSERV-MIB", "diffServMinRateStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBMinRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBMinRateGroup.setDescription("The Minimum Rate Parameter Group contains the objects that describe packet schedulers' minimum rate or priority guarantees.")

diffServMIBMaxRateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 97, 2, 2, 15)
)
diffServMIBMaxRateGroup.setObjects(
      *(("DIFFSERV-MIB", "diffServMaxRateNextFree"),
        ("DIFFSERV-MIB", "diffServMaxRateAbsolute"),
        ("DIFFSERV-MIB", "diffServMaxRateRelative"),
        ("DIFFSERV-MIB", "diffServMaxRateThreshold"),
        ("DIFFSERV-MIB", "diffServMaxRateStorage"),
        ("DIFFSERV-MIB", "diffServMaxRateStatus"))
)
if mibBuilder.loadTexts:
    diffServMIBMaxRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    diffServMIBMaxRateGroup.setDescription("The Maximum Rate Parameter Group contains the objects that describe packet schedulers' maximum rate guarantees.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

diffServMIBFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 97, 2, 1, 1)
)
diffServMIBFullCompliance.setObjects(
      *(("IF-MIB", "ifCounterDiscontinuityGroup"),
        ("DIFFSERV-MIB", "diffServMIBDataPathGroup"),
        ("DIFFSERV-MIB", "diffServMIBClfrGroup"),
        ("DIFFSERV-MIB", "diffServMIBClfrElementGroup"),
        ("DIFFSERV-MIB", "diffServMIBMultiFieldClfrGroup"),
        ("DIFFSERV-MIB", "diffServMIBActionGroup"),
        ("DIFFSERV-MIB", "diffServMIBAlgDropGroup"),
        ("DIFFSERV-MIB", "diffServMIBQGroup"),
        ("DIFFSERV-MIB", "diffServMIBSchedulerGroup"),
        ("DIFFSERV-MIB", "diffServMIBMaxRateGroup"),
        ("DIFFSERV-MIB", "diffServMIBMinRateGroup"),
        ("DIFFSERV-MIB", "diffServMIBCounterGroup"),
        ("DIFFSERV-MIB", "diffServMIBMeterGroup"),
        ("DIFFSERV-MIB", "diffServMIBTBParamGroup"),
        ("DIFFSERV-MIB", "diffServMIBDscpMarkActGroup"),
        ("DIFFSERV-MIB", "diffServMIBRandomDropGroup"))
)
if mibBuilder.loadTexts:
    diffServMIBFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    diffServMIBFullCompliance.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB.")

diffServMIBReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 97, 2, 1, 2)
)
diffServMIBReadOnlyCompliance.setObjects(
      *(("IF-MIB", "ifCounterDiscontinuityGroup"),
        ("DIFFSERV-MIB", "diffServMIBDataPathGroup"),
        ("DIFFSERV-MIB", "diffServMIBClfrGroup"),
        ("DIFFSERV-MIB", "diffServMIBClfrElementGroup"),
        ("DIFFSERV-MIB", "diffServMIBMultiFieldClfrGroup"),
        ("DIFFSERV-MIB", "diffServMIBActionGroup"),
        ("DIFFSERV-MIB", "diffServMIBAlgDropGroup"),
        ("DIFFSERV-MIB", "diffServMIBQGroup"),
        ("DIFFSERV-MIB", "diffServMIBSchedulerGroup"),
        ("DIFFSERV-MIB", "diffServMIBMaxRateGroup"),
        ("DIFFSERV-MIB", "diffServMIBMinRateGroup"),
        ("DIFFSERV-MIB", "diffServMIBCounterGroup"),
        ("DIFFSERV-MIB", "diffServMIBMeterGroup"),
        ("DIFFSERV-MIB", "diffServMIBTBParamGroup"),
        ("DIFFSERV-MIB", "diffServMIBDscpMarkActGroup"),
        ("DIFFSERV-MIB", "diffServMIBRandomDropGroup"))
)
if mibBuilder.loadTexts:
    diffServMIBReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    diffServMIBReadOnlyCompliance.setDescription("When this MIB is implemented without support for read-create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DIFFSERV-MIB",
    **{"IndexInteger": IndexInteger,
       "IndexIntegerNextFree": IndexIntegerNextFree,
       "IfDirection": IfDirection,
       "diffServMib": diffServMib,
       "diffServMIBObjects": diffServMIBObjects,
       "diffServDataPath": diffServDataPath,
       "diffServDataPathTable": diffServDataPathTable,
       "diffServDataPathEntry": diffServDataPathEntry,
       "diffServDataPathIfDirection": diffServDataPathIfDirection,
       "diffServDataPathStart": diffServDataPathStart,
       "diffServDataPathStorage": diffServDataPathStorage,
       "diffServDataPathStatus": diffServDataPathStatus,
       "diffServClassifier": diffServClassifier,
       "diffServClfrNextFree": diffServClfrNextFree,
       "diffServClfrTable": diffServClfrTable,
       "diffServClfrEntry": diffServClfrEntry,
       "diffServClfrId": diffServClfrId,
       "diffServClfrStorage": diffServClfrStorage,
       "diffServClfrStatus": diffServClfrStatus,
       "diffServClfrElementNextFree": diffServClfrElementNextFree,
       "diffServClfrElementTable": diffServClfrElementTable,
       "diffServClfrElementEntry": diffServClfrElementEntry,
       "diffServClfrElementId": diffServClfrElementId,
       "diffServClfrElementPrecedence": diffServClfrElementPrecedence,
       "diffServClfrElementNext": diffServClfrElementNext,
       "diffServClfrElementSpecific": diffServClfrElementSpecific,
       "diffServClfrElementStorage": diffServClfrElementStorage,
       "diffServClfrElementStatus": diffServClfrElementStatus,
       "diffServMultiFieldClfrNextFree": diffServMultiFieldClfrNextFree,
       "diffServMultiFieldClfrTable": diffServMultiFieldClfrTable,
       "diffServMultiFieldClfrEntry": diffServMultiFieldClfrEntry,
       "diffServMultiFieldClfrId": diffServMultiFieldClfrId,
       "diffServMultiFieldClfrAddrType": diffServMultiFieldClfrAddrType,
       "diffServMultiFieldClfrDstAddr": diffServMultiFieldClfrDstAddr,
       "diffServMultiFieldClfrDstPrefixLength": diffServMultiFieldClfrDstPrefixLength,
       "diffServMultiFieldClfrSrcAddr": diffServMultiFieldClfrSrcAddr,
       "diffServMultiFieldClfrSrcPrefixLength": diffServMultiFieldClfrSrcPrefixLength,
       "diffServMultiFieldClfrDscp": diffServMultiFieldClfrDscp,
       "diffServMultiFieldClfrFlowId": diffServMultiFieldClfrFlowId,
       "diffServMultiFieldClfrProtocol": diffServMultiFieldClfrProtocol,
       "diffServMultiFieldClfrDstL4PortMin": diffServMultiFieldClfrDstL4PortMin,
       "diffServMultiFieldClfrDstL4PortMax": diffServMultiFieldClfrDstL4PortMax,
       "diffServMultiFieldClfrSrcL4PortMin": diffServMultiFieldClfrSrcL4PortMin,
       "diffServMultiFieldClfrSrcL4PortMax": diffServMultiFieldClfrSrcL4PortMax,
       "diffServMultiFieldClfrStorage": diffServMultiFieldClfrStorage,
       "diffServMultiFieldClfrStatus": diffServMultiFieldClfrStatus,
       "diffServMeter": diffServMeter,
       "diffServMeterNextFree": diffServMeterNextFree,
       "diffServMeterTable": diffServMeterTable,
       "diffServMeterEntry": diffServMeterEntry,
       "diffServMeterId": diffServMeterId,
       "diffServMeterSucceedNext": diffServMeterSucceedNext,
       "diffServMeterFailNext": diffServMeterFailNext,
       "diffServMeterSpecific": diffServMeterSpecific,
       "diffServMeterStorage": diffServMeterStorage,
       "diffServMeterStatus": diffServMeterStatus,
       "diffServTBParam": diffServTBParam,
       "diffServTBParamNextFree": diffServTBParamNextFree,
       "diffServTBParamTable": diffServTBParamTable,
       "diffServTBParamEntry": diffServTBParamEntry,
       "diffServTBParamId": diffServTBParamId,
       "diffServTBParamType": diffServTBParamType,
       "diffServTBParamRate": diffServTBParamRate,
       "diffServTBParamBurstSize": diffServTBParamBurstSize,
       "diffServTBParamInterval": diffServTBParamInterval,
       "diffServTBParamStorage": diffServTBParamStorage,
       "diffServTBParamStatus": diffServTBParamStatus,
       "diffServAction": diffServAction,
       "diffServActionNextFree": diffServActionNextFree,
       "diffServActionTable": diffServActionTable,
       "diffServActionEntry": diffServActionEntry,
       "diffServActionId": diffServActionId,
       "diffServActionInterface": diffServActionInterface,
       "diffServActionNext": diffServActionNext,
       "diffServActionSpecific": diffServActionSpecific,
       "diffServActionStorage": diffServActionStorage,
       "diffServActionStatus": diffServActionStatus,
       "diffServDscpMarkActTable": diffServDscpMarkActTable,
       "diffServDscpMarkActEntry": diffServDscpMarkActEntry,
       "diffServDscpMarkActDscp": diffServDscpMarkActDscp,
       "diffServCountActNextFree": diffServCountActNextFree,
       "diffServCountActTable": diffServCountActTable,
       "diffServCountActEntry": diffServCountActEntry,
       "diffServCountActId": diffServCountActId,
       "diffServCountActOctets": diffServCountActOctets,
       "diffServCountActPkts": diffServCountActPkts,
       "diffServCountActStorage": diffServCountActStorage,
       "diffServCountActStatus": diffServCountActStatus,
       "diffServAlgDrop": diffServAlgDrop,
       "diffServAlgDropNextFree": diffServAlgDropNextFree,
       "diffServAlgDropTable": diffServAlgDropTable,
       "diffServAlgDropEntry": diffServAlgDropEntry,
       "diffServAlgDropId": diffServAlgDropId,
       "diffServAlgDropType": diffServAlgDropType,
       "diffServAlgDropNext": diffServAlgDropNext,
       "diffServAlgDropQMeasure": diffServAlgDropQMeasure,
       "diffServAlgDropQThreshold": diffServAlgDropQThreshold,
       "diffServAlgDropSpecific": diffServAlgDropSpecific,
       "diffServAlgDropOctets": diffServAlgDropOctets,
       "diffServAlgDropPkts": diffServAlgDropPkts,
       "diffServAlgRandomDropOctets": diffServAlgRandomDropOctets,
       "diffServAlgRandomDropPkts": diffServAlgRandomDropPkts,
       "diffServAlgDropStorage": diffServAlgDropStorage,
       "diffServAlgDropStatus": diffServAlgDropStatus,
       "diffServRandomDropNextFree": diffServRandomDropNextFree,
       "diffServRandomDropTable": diffServRandomDropTable,
       "diffServRandomDropEntry": diffServRandomDropEntry,
       "diffServRandomDropId": diffServRandomDropId,
       "diffServRandomDropMinThreshBytes": diffServRandomDropMinThreshBytes,
       "diffServRandomDropMinThreshPkts": diffServRandomDropMinThreshPkts,
       "diffServRandomDropMaxThreshBytes": diffServRandomDropMaxThreshBytes,
       "diffServRandomDropMaxThreshPkts": diffServRandomDropMaxThreshPkts,
       "diffServRandomDropProbMax": diffServRandomDropProbMax,
       "diffServRandomDropWeight": diffServRandomDropWeight,
       "diffServRandomDropSamplingRate": diffServRandomDropSamplingRate,
       "diffServRandomDropStorage": diffServRandomDropStorage,
       "diffServRandomDropStatus": diffServRandomDropStatus,
       "diffServQueue": diffServQueue,
       "diffServQNextFree": diffServQNextFree,
       "diffServQTable": diffServQTable,
       "diffServQEntry": diffServQEntry,
       "diffServQId": diffServQId,
       "diffServQNext": diffServQNext,
       "diffServQMinRate": diffServQMinRate,
       "diffServQMaxRate": diffServQMaxRate,
       "diffServQStorage": diffServQStorage,
       "diffServQStatus": diffServQStatus,
       "diffServScheduler": diffServScheduler,
       "diffServSchedulerNextFree": diffServSchedulerNextFree,
       "diffServSchedulerTable": diffServSchedulerTable,
       "diffServSchedulerEntry": diffServSchedulerEntry,
       "diffServSchedulerId": diffServSchedulerId,
       "diffServSchedulerNext": diffServSchedulerNext,
       "diffServSchedulerMethod": diffServSchedulerMethod,
       "diffServSchedulerMinRate": diffServSchedulerMinRate,
       "diffServSchedulerMaxRate": diffServSchedulerMaxRate,
       "diffServSchedulerStorage": diffServSchedulerStorage,
       "diffServSchedulerStatus": diffServSchedulerStatus,
       "diffServMinRateNextFree": diffServMinRateNextFree,
       "diffServMinRateTable": diffServMinRateTable,
       "diffServMinRateEntry": diffServMinRateEntry,
       "diffServMinRateId": diffServMinRateId,
       "diffServMinRatePriority": diffServMinRatePriority,
       "diffServMinRateAbsolute": diffServMinRateAbsolute,
       "diffServMinRateRelative": diffServMinRateRelative,
       "diffServMinRateStorage": diffServMinRateStorage,
       "diffServMinRateStatus": diffServMinRateStatus,
       "diffServMaxRateNextFree": diffServMaxRateNextFree,
       "diffServMaxRateTable": diffServMaxRateTable,
       "diffServMaxRateEntry": diffServMaxRateEntry,
       "diffServMaxRateId": diffServMaxRateId,
       "diffServMaxRateLevel": diffServMaxRateLevel,
       "diffServMaxRateAbsolute": diffServMaxRateAbsolute,
       "diffServMaxRateRelative": diffServMaxRateRelative,
       "diffServMaxRateThreshold": diffServMaxRateThreshold,
       "diffServMaxRateStorage": diffServMaxRateStorage,
       "diffServMaxRateStatus": diffServMaxRateStatus,
       "diffServMIBConformance": diffServMIBConformance,
       "diffServMIBCompliances": diffServMIBCompliances,
       "diffServMIBFullCompliance": diffServMIBFullCompliance,
       "diffServMIBReadOnlyCompliance": diffServMIBReadOnlyCompliance,
       "diffServMIBGroups": diffServMIBGroups,
       "diffServMIBDataPathGroup": diffServMIBDataPathGroup,
       "diffServMIBClfrGroup": diffServMIBClfrGroup,
       "diffServMIBClfrElementGroup": diffServMIBClfrElementGroup,
       "diffServMIBMultiFieldClfrGroup": diffServMIBMultiFieldClfrGroup,
       "diffServMIBMeterGroup": diffServMIBMeterGroup,
       "diffServMIBTBParamGroup": diffServMIBTBParamGroup,
       "diffServMIBActionGroup": diffServMIBActionGroup,
       "diffServMIBDscpMarkActGroup": diffServMIBDscpMarkActGroup,
       "diffServMIBCounterGroup": diffServMIBCounterGroup,
       "diffServMIBAlgDropGroup": diffServMIBAlgDropGroup,
       "diffServMIBRandomDropGroup": diffServMIBRandomDropGroup,
       "diffServMIBQGroup": diffServMIBQGroup,
       "diffServMIBSchedulerGroup": diffServMIBSchedulerGroup,
       "diffServMIBMinRateGroup": diffServMIBMinRateGroup,
       "diffServMIBMaxRateGroup": diffServMIBMaxRateGroup,
       "diffServMIBAdmin": diffServMIBAdmin,
       "diffServTBMeters": diffServTBMeters,
       "diffServTBParamSimpleTokenBucket": diffServTBParamSimpleTokenBucket,
       "diffServTBParamAvgRate": diffServTBParamAvgRate,
       "diffServTBParamSrTCMBlind": diffServTBParamSrTCMBlind,
       "diffServTBParamSrTCMAware": diffServTBParamSrTCMAware,
       "diffServTBParamTrTCMBlind": diffServTBParamTrTCMBlind,
       "diffServTBParamTrTCMAware": diffServTBParamTrTCMAware,
       "diffServTBParamTswTCM": diffServTBParamTswTCM,
       "diffServSchedulers": diffServSchedulers,
       "diffServSchedulerPriority": diffServSchedulerPriority,
       "diffServSchedulerWRR": diffServSchedulerWRR,
       "diffServSchedulerWFQ": diffServSchedulerWFQ}
)
