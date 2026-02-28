# SNMP MIB module (FIBRE-CHANNEL-FE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\FIBRE-CHANNEL-FE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:29:55 2026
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "mib-2")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

fcFeMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 75)
)
if mibBuilder.loadTexts:
    fcFeMIB.setRevisions(
        ("2000-05-18 00:00",)
    )
if mibBuilder.loadTexts:
    fcFeMIB.setLastUpdated("200005180000Z")
if mibBuilder.loadTexts:
    fcFeMIB.setOrganization("IETF IPFC Working Group")
if mibBuilder.loadTexts:
    fcFeMIB.setContactInfo("Kha Sin Teow Brocade Communications Systems, 1901 Guadalupe Parkway, San Jose, CA 95131 U.S.A Tel: +1 408 487 8180 Fax: +1 408 487 8190 Email: khasin@Brocade.COM WG Mailing list:ipfc@standards.gadzoox.com To Subscribe: ipfc-request@standards.gadzoox.com In Body: subscribe")
if mibBuilder.loadTexts:
    fcFeMIB.setDescription("The MIB module for Fibre Channel Fabric Element.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MilliSeconds(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents time unit value in milliseconds."


class MicroSeconds(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents time unit value in microseconds."


class FcNameId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8

    if mibBuilder.loadTexts:
        description = "Represents the Worldwide Name associated with a Fibre Channel (FC) entity."


class FcAddressId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 3),
    )
    fixed_length = 3

    if mibBuilder.loadTexts:
        description = "Represents Fibre Channel Address ID, a 24-bit value unique within the address space of a Fabric."


class FcRxDataFieldSize(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(128, 2112),
    )

    if mibBuilder.loadTexts:
        description = "Represents the receive data field size of an NxPort or FxPort."


class FcBbCredit(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )

    if mibBuilder.loadTexts:
        description = "Represents the buffer-to-buffer credit of an NxPort or FxPort."


class FcphVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Represents the version of FC-PH supported by an NxPort or FxPort."


class FcStackedConnMode(TextualConvention, Integer32):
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
        *(("none", 1),
          ("transparent", 2),
          ("lockedDown", 3))
    )

    if mibBuilder.loadTexts:
        description = "Represents an enumerated value used to indicate the Class 1 Stacked Connect Mode supported by an NxPort or FxPort."


class FcCosCap(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("classF", 0),
          ("class1", 1),
          ("class2", 2),
          ("class3", 3),
          ("class4", 4),
          ("class5", 5),
          ("class6", 6))
    )
    if mibBuilder.loadTexts:
        description = "Represents the class of service capability of an NxPort or FxPort."


class FcFeModuleCapacity(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents the maximum number of modules within a Fabric Element."


class FcFeFxPortCapacity(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents the maximum number of FxPorts within a module."


class FcFeModuleIndex(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents the module index within a conceptual table."


class FcFeFxPortIndex(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents the FxPort index within a conceptual table."


class FcFeNxPortIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 126),
    )

    if mibBuilder.loadTexts:
        description = "Represents the NxPort index within a conceptual table."


class FcBbCreditModel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("regular", 1),
          ("alternate", 2))
    )

    if mibBuilder.loadTexts:
        description = "Represents the BB_Credit model of an FxPort."


# MIB Managed Objects in the order of their OIDs

_FcFeMIBObjects_ObjectIdentity = ObjectIdentity
fcFeMIBObjects = _FcFeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 1)
)
_FcFeConfig_ObjectIdentity = ObjectIdentity
fcFeConfig = _FcFeConfig_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 1, 1)
)
_FcFeFabricName_Type = FcNameId
_FcFeFabricName_Object = MibScalar
fcFeFabricName = _FcFeFabricName_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 1),
    _FcFeFabricName_Type()
)
fcFeFabricName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFeFabricName.setStatus("current")
if mibBuilder.loadTexts:
    fcFeFabricName.setDescription("The Name_Identifier of the Fabric to which this Fabric Element belongs.")
_FcFeElementName_Type = FcNameId
_FcFeElementName_Object = MibScalar
fcFeElementName = _FcFeElementName_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 2),
    _FcFeElementName_Type()
)
fcFeElementName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFeElementName.setStatus("current")
if mibBuilder.loadTexts:
    fcFeElementName.setDescription("The Name_Identifier of the Fabric Element.")
_FcFeModuleCapacity_Type = FcFeModuleCapacity
_FcFeModuleCapacity_Object = MibScalar
fcFeModuleCapacity = _FcFeModuleCapacity_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 3),
    _FcFeModuleCapacity_Type()
)
fcFeModuleCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFeModuleCapacity.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleCapacity.setDescription("The maximum number of modules in the Fabric Element, regardless of their current state.")
_FcFeModuleTable_Object = MibTable
fcFeModuleTable = _FcFeModuleTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4)
)
if mibBuilder.loadTexts:
    fcFeModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleTable.setDescription("A table that contains, one entry for each module in the Fabric Element, information of the modules.")
_FcFeModuleEntry_Object = MibTableRow
fcFeModuleEntry = _FcFeModuleEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1)
)
fcFeModuleEntry.setIndexNames(
    (0, "FIBRE-CHANNEL-FE-MIB", "fcFeModuleIndex"),
)
if mibBuilder.loadTexts:
    fcFeModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleEntry.setDescription("An entry containing the configuration parameters of a module.")
_FcFeModuleIndex_Type = FcFeModuleIndex
_FcFeModuleIndex_Object = MibTableColumn
fcFeModuleIndex = _FcFeModuleIndex_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 1),
    _FcFeModuleIndex_Type()
)
fcFeModuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcFeModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleIndex.setDescription("This object identifies the module within the Fabric Element for which this entry contains information. This value is never greater than fcFeModuleCapacity.")
_FcFeModuleDescr_Type = SnmpAdminString
_FcFeModuleDescr_Object = MibTableColumn
fcFeModuleDescr = _FcFeModuleDescr_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 2),
    _FcFeModuleDescr_Type()
)
fcFeModuleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFeModuleDescr.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleDescr.setDescription("A textual description of the module. This value should include the full name and version identification of the module.")
_FcFeModuleObjectID_Type = ObjectIdentifier
_FcFeModuleObjectID_Object = MibTableColumn
fcFeModuleObjectID = _FcFeModuleObjectID_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 3),
    _FcFeModuleObjectID_Type()
)
fcFeModuleObjectID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFeModuleObjectID.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleObjectID.setDescription("The vendor's authoritative identification of the module. This value may be allocated within the SMI enterprises subtree (1.3.6.1.4.1) and provides a straight-forward and unambiguous means for determining what kind of module is being managed. For example, this object could take the value 1.3.6.1.4.1.99649.3.9 if vendor 'Neufe Inc.' was assigned the subtree 1.3.6.1.4.1.99649, and had assigned the identifier 1.3.6.1.4.1.99649.3.9 to its 'FeFiFo-16 PlugInCard.'")


class _FcFeModuleOperStatus_Type(Integer32):
    """Custom type fcFeModuleOperStatus based on Integer32"""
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
        *(("online", 1),
          ("offline", 2),
          ("testing", 3),
          ("faulty", 4))
    )


_FcFeModuleOperStatus_Type.__name__ = "Integer32"
_FcFeModuleOperStatus_Object = MibTableColumn
fcFeModuleOperStatus = _FcFeModuleOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 4),
    _FcFeModuleOperStatus_Type()
)
fcFeModuleOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFeModuleOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleOperStatus.setDescription("This object indicates the operational status of the module: online(1) the module is functioning properly; offline(2) the module is not available; testing(3) the module is under testing; and faulty(4) the module is defective in some way.")
_FcFeModuleLastChange_Type = TimeStamp
_FcFeModuleLastChange_Object = MibTableColumn
fcFeModuleLastChange = _FcFeModuleLastChange_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 5),
    _FcFeModuleLastChange_Type()
)
fcFeModuleLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFeModuleLastChange.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleLastChange.setDescription("This object contains the value of sysUpTime when the module entered its current operational status. A value of zero indicates that the operational status of the module has not changed since the agent last restarted.")
_FcFeModuleFxPortCapacity_Type = FcFeFxPortCapacity
_FcFeModuleFxPortCapacity_Object = MibTableColumn
fcFeModuleFxPortCapacity = _FcFeModuleFxPortCapacity_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 6),
    _FcFeModuleFxPortCapacity_Type()
)
fcFeModuleFxPortCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFeModuleFxPortCapacity.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleFxPortCapacity.setDescription("The number of FxPort that can be contained within the module. Within each module, the ports are uniquely numbered in the range from 1 to fcFeModuleFxPortCapacity inclusive. However, the numbers are not required to be contiguous.")
_FcFeModuleName_Type = FcNameId
_FcFeModuleName_Object = MibTableColumn
fcFeModuleName = _FcFeModuleName_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 4, 1, 7),
    _FcFeModuleName_Type()
)
fcFeModuleName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFeModuleName.setStatus("current")
if mibBuilder.loadTexts:
    fcFeModuleName.setDescription("The Name_Identifier of the module.")
_FcFxPortTable_Object = MibTable
fcFxPortTable = _FcFxPortTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5)
)
if mibBuilder.loadTexts:
    fcFxPortTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortTable.setDescription("A table that contains, one entry for each FxPort in the Fabric Element, configuration and service parameters of the FxPorts.")
_FcFxPortEntry_Object = MibTableRow
fcFxPortEntry = _FcFxPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1)
)
fcFxPortEntry.setIndexNames(
    (0, "FIBRE-CHANNEL-FE-MIB", "fcFeModuleIndex"),
    (0, "FIBRE-CHANNEL-FE-MIB", "fcFxPortIndex"),
)
if mibBuilder.loadTexts:
    fcFxPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortEntry.setDescription("An entry containing the configuration and service parameters of a FxPort.")
_FcFxPortIndex_Type = FcFeFxPortIndex
_FcFxPortIndex_Object = MibTableColumn
fcFxPortIndex = _FcFxPortIndex_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 1),
    _FcFxPortIndex_Type()
)
fcFxPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcFxPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortIndex.setDescription("This object identifies the FxPort within the module. This number ranges from 1 to the value of fcFeModulePortCapacity for the associated module. The value remains constant for the identified FxPort until the module is re-initialized.")
_FcFxPortName_Type = FcNameId
_FcFxPortName_Object = MibTableColumn
fcFxPortName = _FcFxPortName_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 2),
    _FcFxPortName_Type()
)
fcFxPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortName.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortName.setDescription("The World_wide Name of this FxPort. Each FxPort has a unique Port World_wide Name within the Fabric.")
_FcFxPortFcphVersionHigh_Type = FcphVersion
_FcFxPortFcphVersionHigh_Object = MibTableColumn
fcFxPortFcphVersionHigh = _FcFxPortFcphVersionHigh_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 3),
    _FcFxPortFcphVersionHigh_Type()
)
fcFxPortFcphVersionHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortFcphVersionHigh.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortFcphVersionHigh.setDescription("The highest or most recent version of FC-PH that the FxPort is configured to support.")
_FcFxPortFcphVersionLow_Type = FcphVersion
_FcFxPortFcphVersionLow_Object = MibTableColumn
fcFxPortFcphVersionLow = _FcFxPortFcphVersionLow_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 4),
    _FcFxPortFcphVersionLow_Type()
)
fcFxPortFcphVersionLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortFcphVersionLow.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortFcphVersionLow.setDescription("The lowest or earliest version of FC-PH that the FxPort is configured to support.")
_FcFxPortBbCredit_Type = FcBbCredit
_FcFxPortBbCredit_Object = MibTableColumn
fcFxPortBbCredit = _FcFxPortBbCredit_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 5),
    _FcFxPortBbCredit_Type()
)
fcFxPortBbCredit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortBbCredit.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortBbCredit.setUnits("buffers")
if mibBuilder.loadTexts:
    fcFxPortBbCredit.setDescription("The total number of receive buffers available for holding Class 1 connect-request, Class 2 or 3 frames from the attached NxPort. It is for buffer-to-buffer flow control in the direction from the attached NxPort (if applicable) to FxPort.")
_FcFxPortRxBufSize_Type = FcRxDataFieldSize
_FcFxPortRxBufSize_Object = MibTableColumn
fcFxPortRxBufSize = _FcFxPortRxBufSize_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 6),
    _FcFxPortRxBufSize_Type()
)
fcFxPortRxBufSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortRxBufSize.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortRxBufSize.setUnits("bytes")
if mibBuilder.loadTexts:
    fcFxPortRxBufSize.setDescription("The largest Data_Field Size (in octets) for an FT_1 frame that can be received by the FxPort.")
_FcFxPortRatov_Type = MilliSeconds
_FcFxPortRatov_Object = MibTableColumn
fcFxPortRatov = _FcFxPortRatov_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 7),
    _FcFxPortRatov_Type()
)
fcFxPortRatov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortRatov.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortRatov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcFxPortRatov.setDescription("The Resource_Allocation_Timeout Value configured for the FxPort. This is used as the timeout value for determining when to reuse an NxPort resource such as a Recovery_Qualifier. It represents E_D_TOV (see next object) plus twice the maximum time that a frame may be delayed within the Fabric and still be delivered.")
_FcFxPortEdtov_Type = MilliSeconds
_FcFxPortEdtov_Object = MibTableColumn
fcFxPortEdtov = _FcFxPortEdtov_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 8),
    _FcFxPortEdtov_Type()
)
fcFxPortEdtov.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortEdtov.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortEdtov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcFxPortEdtov.setDescription("The E_D_TOV value configured for the FxPort. The Error_Detect_Timeout Value is used as the timeout value for detecting an error condition.")
_FcFxPortCosSupported_Type = FcCosCap
_FcFxPortCosSupported_Object = MibTableColumn
fcFxPortCosSupported = _FcFxPortCosSupported_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 9),
    _FcFxPortCosSupported_Type()
)
fcFxPortCosSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCosSupported.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCosSupported.setDescription("A value indicating the set of Classes of Service supported by the FxPort.")
_FcFxPortIntermixSupported_Type = TruthValue
_FcFxPortIntermixSupported_Object = MibTableColumn
fcFxPortIntermixSupported = _FcFxPortIntermixSupported_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 10),
    _FcFxPortIntermixSupported_Type()
)
fcFxPortIntermixSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortIntermixSupported.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortIntermixSupported.setDescription("A flag indicating whether or not the FxPort supports an Intermixed Dedicated Connection.")
_FcFxPortStackedConnMode_Type = FcStackedConnMode
_FcFxPortStackedConnMode_Object = MibTableColumn
fcFxPortStackedConnMode = _FcFxPortStackedConnMode_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 11),
    _FcFxPortStackedConnMode_Type()
)
fcFxPortStackedConnMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortStackedConnMode.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortStackedConnMode.setDescription("A value indicating the mode of Stacked Connect supported by the FxPort.")
_FcFxPortClass2SeqDeliv_Type = TruthValue
_FcFxPortClass2SeqDeliv_Object = MibTableColumn
fcFxPortClass2SeqDeliv = _FcFxPortClass2SeqDeliv_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 12),
    _FcFxPortClass2SeqDeliv_Type()
)
fcFxPortClass2SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortClass2SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortClass2SeqDeliv.setDescription("A flag indicating whether or not Class 2 Sequential Delivery is supported by the FxPort.")
_FcFxPortClass3SeqDeliv_Type = TruthValue
_FcFxPortClass3SeqDeliv_Object = MibTableColumn
fcFxPortClass3SeqDeliv = _FcFxPortClass3SeqDeliv_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 13),
    _FcFxPortClass3SeqDeliv_Type()
)
fcFxPortClass3SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortClass3SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortClass3SeqDeliv.setDescription("A flag indicating whether or not Class 3 Sequential Delivery is supported by the FxPort.")
_FcFxPortHoldTime_Type = MicroSeconds
_FcFxPortHoldTime_Object = MibTableColumn
fcFxPortHoldTime = _FcFxPortHoldTime_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 1, 5, 1, 14),
    _FcFxPortHoldTime_Type()
)
fcFxPortHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortHoldTime.setUnits("microseconds")
if mibBuilder.loadTexts:
    fcFxPortHoldTime.setDescription("The maximum time (in microseconds) that the FxPort shall hold a frame before discarding the frame if it is unable to deliver the frame. The value 0 means that the FxPort does not support this parameter.")
_FcFeStatus_ObjectIdentity = ObjectIdentity
fcFeStatus = _FcFeStatus_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 1, 2)
)
_FcFxPortStatusTable_Object = MibTable
fcFxPortStatusTable = _FcFxPortStatusTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 1)
)
if mibBuilder.loadTexts:
    fcFxPortStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortStatusTable.setDescription("A table that contains, one entry for each FxPort in the Fabric Element, operational status and parameters of the FxPorts.")
_FcFxPortStatusEntry_Object = MibTableRow
fcFxPortStatusEntry = _FcFxPortStatusEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    fcFxPortStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortStatusEntry.setDescription("An entry containing operational status and parameters of a FxPort.")
_FcFxPortID_Type = FcAddressId
_FcFxPortID_Object = MibTableColumn
fcFxPortID = _FcFxPortID_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 1, 1, 1),
    _FcFxPortID_Type()
)
fcFxPortID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortID.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortID.setDescription("The address identifier by which this FxPort is identified within the Fabric. The FxPort may assign its address identifier to its attached NxPort(s) during Fabric Login.")
_FcFxPortBbCreditAvailable_Type = Gauge32
_FcFxPortBbCreditAvailable_Object = MibTableColumn
fcFxPortBbCreditAvailable = _FcFxPortBbCreditAvailable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 1, 1, 2),
    _FcFxPortBbCreditAvailable_Type()
)
fcFxPortBbCreditAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortBbCreditAvailable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortBbCreditAvailable.setUnits("buffers")
if mibBuilder.loadTexts:
    fcFxPortBbCreditAvailable.setDescription("The number of buffers currently available for receiving frames from the attached port in the buffer-to-buffer flow control. The value should be less than or equal to fcFxPortBbCredit.")


class _FcFxPortOperMode_Type(Integer32):
    """Custom type fcFxPortOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("fPort", 2),
          ("flPort", 3))
    )


_FcFxPortOperMode_Type.__name__ = "Integer32"
_FcFxPortOperMode_Object = MibTableColumn
fcFxPortOperMode = _FcFxPortOperMode_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 1, 1, 3),
    _FcFxPortOperMode_Type()
)
fcFxPortOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortOperMode.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortOperMode.setDescription("The current operational mode of the FxPort.")


class _FcFxPortAdminMode_Type(Integer32):
    """Custom type fcFxPortAdminMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("fPort", 2),
          ("flPort", 3))
    )


_FcFxPortAdminMode_Type.__name__ = "Integer32"
_FcFxPortAdminMode_Object = MibTableColumn
fcFxPortAdminMode = _FcFxPortAdminMode_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 1, 1, 4),
    _FcFxPortAdminMode_Type()
)
fcFxPortAdminMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFxPortAdminMode.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortAdminMode.setDescription("The desired operational mode of the FxPort.")
_FcFxPortPhysTable_Object = MibTable
fcFxPortPhysTable = _FcFxPortPhysTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 2)
)
if mibBuilder.loadTexts:
    fcFxPortPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPhysTable.setDescription("A table that contains, one entry for each FxPort in the Fabric Element, physical level status and parameters of the FxPorts.")
_FcFxPortPhysEntry_Object = MibTableRow
fcFxPortPhysEntry = _FcFxPortPhysEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    fcFxPortPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPhysEntry.setDescription("An entry containing physical level status and parameters of a FxPort.")


class _FcFxPortPhysAdminStatus_Type(Integer32):
    """Custom type fcFxPortPhysAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("online", 1),
          ("offline", 2),
          ("testing", 3))
    )


_FcFxPortPhysAdminStatus_Type.__name__ = "Integer32"
_FcFxPortPhysAdminStatus_Object = MibTableColumn
fcFxPortPhysAdminStatus = _FcFxPortPhysAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 2, 1, 1),
    _FcFxPortPhysAdminStatus_Type()
)
fcFxPortPhysAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFxPortPhysAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPhysAdminStatus.setDescription("The desired state of the FxPort. A management station may place the FxPort in a desired state by setting this object accordingly. The testing(3) state indicates that no operational frames can be passed. When a Fabric Element initializes, all FxPorts start with fcFxPortPhysAdminStatus in the offline(2) state. As the result of either explicit management action or per configuration information accessible by the Fabric Element, fcFxPortPhysAdminStatus is then changed to either the online(1) or testing(3) states, or remains in the offline state.")


class _FcFxPortPhysOperStatus_Type(Integer32):
    """Custom type fcFxPortPhysOperStatus based on Integer32"""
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
        *(("online", 1),
          ("offline", 2),
          ("testing", 3),
          ("linkFailure", 4))
    )


_FcFxPortPhysOperStatus_Type.__name__ = "Integer32"
_FcFxPortPhysOperStatus_Object = MibTableColumn
fcFxPortPhysOperStatus = _FcFxPortPhysOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 2, 1, 2),
    _FcFxPortPhysOperStatus_Type()
)
fcFxPortPhysOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortPhysOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPhysOperStatus.setDescription("The current operational status of the FxPort. The testing(3) indicates that no operational frames can be passed. If fcFxPortPhysAdminStatus is offline(2) then fcFxPortPhysOperStatus should be offline(2). If fcFxPortPhysAdminStatus is changed to online(1) then fcFxPortPhysOperStatus should change to online(1) if the FxPort is ready to accept Fabric Login request from the attached NxPort; it should proceed and remain in the link- failure(4) state if and only if there is a fault that prevents it from going to the online(1) state.")
_FcFxPortPhysLastChange_Type = TimeStamp
_FcFxPortPhysLastChange_Object = MibTableColumn
fcFxPortPhysLastChange = _FcFxPortPhysLastChange_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 2, 1, 3),
    _FcFxPortPhysLastChange_Type()
)
fcFxPortPhysLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortPhysLastChange.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPhysLastChange.setDescription("The value of sysUpTime at the time the FxPort entered its current operational status. A value of zero indicates that the FxPort's operational status has not changed since the agent last restarted.")
_FcFxPortPhysRttov_Type = MilliSeconds
_FcFxPortPhysRttov_Object = MibTableColumn
fcFxPortPhysRttov = _FcFxPortPhysRttov_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 2, 1, 4),
    _FcFxPortPhysRttov_Type()
)
fcFxPortPhysRttov.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFxPortPhysRttov.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPhysRttov.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcFxPortPhysRttov.setDescription("The Receiver_Transmitter_Timeout value of the FxPort. This is used by the receiver logic to detect Loss of Synchronization.")
_FcFxLoginTable_Object = MibTable
fcFxLoginTable = _FcFxLoginTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3)
)
if mibBuilder.loadTexts:
    fcFxLoginTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxLoginTable.setDescription("A table that contains, one entry for each NxPort attached to a particular FxPort in the Fabric Element, services parameters established from the most recent Fabric Login, explicit or implicit. Note that an FxPort may have one or more NxPort attached to it.")
_FcFxLoginEntry_Object = MibTableRow
fcFxLoginEntry = _FcFxLoginEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1)
)
fcFxLoginEntry.setIndexNames(
    (0, "FIBRE-CHANNEL-FE-MIB", "fcFeModuleIndex"),
    (0, "FIBRE-CHANNEL-FE-MIB", "fcFxPortIndex"),
    (0, "FIBRE-CHANNEL-FE-MIB", "fcFxPortNxLoginIndex"),
)
if mibBuilder.loadTexts:
    fcFxLoginEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxLoginEntry.setDescription("An entry containing service parameters established from a successful Fabric Login.")
_FcFxPortNxLoginIndex_Type = FcFeNxPortIndex
_FcFxPortNxLoginIndex_Object = MibTableColumn
fcFxPortNxLoginIndex = _FcFxPortNxLoginIndex_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 1),
    _FcFxPortNxLoginIndex_Type()
)
fcFxPortNxLoginIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fcFxPortNxLoginIndex.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortNxLoginIndex.setDescription("The object identifies the associated NxPort in the attachment for which the entry contains information.")
_FcFxPortFcphVersionAgreed_Type = FcphVersion
_FcFxPortFcphVersionAgreed_Object = MibTableColumn
fcFxPortFcphVersionAgreed = _FcFxPortFcphVersionAgreed_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 2),
    _FcFxPortFcphVersionAgreed_Type()
)
fcFxPortFcphVersionAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortFcphVersionAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortFcphVersionAgreed.setDescription("The version of FC-PH that the FxPort has agreed to support from the Fabric Login")
_FcFxPortNxPortBbCredit_Type = FcBbCredit
_FcFxPortNxPortBbCredit_Object = MibTableColumn
fcFxPortNxPortBbCredit = _FcFxPortNxPortBbCredit_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 3),
    _FcFxPortNxPortBbCredit_Type()
)
fcFxPortNxPortBbCredit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortNxPortBbCredit.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortNxPortBbCredit.setUnits("buffers")
if mibBuilder.loadTexts:
    fcFxPortNxPortBbCredit.setDescription("The total number of buffers available for holding Class 1 connect-request, Class 2 or Class 3 frames to be transmitted to the attached NxPort. It is for buffer-to- buffer flow control in the direction from FxPort to NxPort. The buffer-to-buffer flow control mechanism is indicated in the respective fcFxPortBbCreditModel.")
_FcFxPortNxPortRxDataFieldSize_Type = FcRxDataFieldSize
_FcFxPortNxPortRxDataFieldSize_Object = MibTableColumn
fcFxPortNxPortRxDataFieldSize = _FcFxPortNxPortRxDataFieldSize_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 4),
    _FcFxPortNxPortRxDataFieldSize_Type()
)
fcFxPortNxPortRxDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortNxPortRxDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortNxPortRxDataFieldSize.setUnits("bytes")
if mibBuilder.loadTexts:
    fcFxPortNxPortRxDataFieldSize.setDescription("The Receive Data Field Size of the attached NxPort. This object specifies the largest Data Field Size for an FT_1 frame that can be received by the NxPort.")
_FcFxPortCosSuppAgreed_Type = FcCosCap
_FcFxPortCosSuppAgreed_Object = MibTableColumn
fcFxPortCosSuppAgreed = _FcFxPortCosSuppAgreed_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 5),
    _FcFxPortCosSuppAgreed_Type()
)
fcFxPortCosSuppAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCosSuppAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCosSuppAgreed.setDescription("A variable indicating that the attached NxPort has requested the FxPort for the support of classes of services and the FxPort has granted the request.")
_FcFxPortIntermixSuppAgreed_Type = TruthValue
_FcFxPortIntermixSuppAgreed_Object = MibTableColumn
fcFxPortIntermixSuppAgreed = _FcFxPortIntermixSuppAgreed_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 6),
    _FcFxPortIntermixSuppAgreed_Type()
)
fcFxPortIntermixSuppAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortIntermixSuppAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortIntermixSuppAgreed.setDescription("A variable indicating that the attached NxPort has requested the FxPort for the support of Intermix and the FxPort has granted the request. This flag is only valid if Class 1 service is supported.")
_FcFxPortStackedConnModeAgreed_Type = FcStackedConnMode
_FcFxPortStackedConnModeAgreed_Object = MibTableColumn
fcFxPortStackedConnModeAgreed = _FcFxPortStackedConnModeAgreed_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 7),
    _FcFxPortStackedConnModeAgreed_Type()
)
fcFxPortStackedConnModeAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortStackedConnModeAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortStackedConnModeAgreed.setDescription("A variable indicating whether the FxPort has agreed to support stacked connect from the Fabric Login. This is only meaningful if Class 1 service has been agreed.")
_FcFxPortClass2SeqDelivAgreed_Type = TruthValue
_FcFxPortClass2SeqDelivAgreed_Object = MibTableColumn
fcFxPortClass2SeqDelivAgreed = _FcFxPortClass2SeqDelivAgreed_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 8),
    _FcFxPortClass2SeqDelivAgreed_Type()
)
fcFxPortClass2SeqDelivAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortClass2SeqDelivAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortClass2SeqDelivAgreed.setDescription("A variable indicating whether the FxPort has agreed to support Class 2 sequential delivery from the Fabric Login. This is only meaningful if Class 2 service has been agreed.")
_FcFxPortClass3SeqDelivAgreed_Type = TruthValue
_FcFxPortClass3SeqDelivAgreed_Object = MibTableColumn
fcFxPortClass3SeqDelivAgreed = _FcFxPortClass3SeqDelivAgreed_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 9),
    _FcFxPortClass3SeqDelivAgreed_Type()
)
fcFxPortClass3SeqDelivAgreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortClass3SeqDelivAgreed.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortClass3SeqDelivAgreed.setDescription("A flag indicating whether the FxPort has agreed to support Class 3 sequential delivery from the Fabric Login. This is only meaningful if Class 3 service has been agreed.")
_FcFxPortNxPortName_Type = FcNameId
_FcFxPortNxPortName_Object = MibTableColumn
fcFxPortNxPortName = _FcFxPortNxPortName_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 10),
    _FcFxPortNxPortName_Type()
)
fcFxPortNxPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortNxPortName.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortNxPortName.setDescription("The port name of the attached NxPort.")
_FcFxPortConnectedNxPort_Type = FcAddressId
_FcFxPortConnectedNxPort_Object = MibTableColumn
fcFxPortConnectedNxPort = _FcFxPortConnectedNxPort_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 11),
    _FcFxPortConnectedNxPort_Type()
)
fcFxPortConnectedNxPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortConnectedNxPort.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortConnectedNxPort.setDescription("The address identifier of the destination NxPort with which this FxPort is currently engaged in a either a Class 1 or loop connection. If this FxPort is not engaged in a connection, then the value of this object is '000000'H.")
_FcFxPortBbCreditModel_Type = FcBbCreditModel
_FcFxPortBbCreditModel_Object = MibTableColumn
fcFxPortBbCreditModel = _FcFxPortBbCreditModel_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 2, 3, 1, 12),
    _FcFxPortBbCreditModel_Type()
)
fcFxPortBbCreditModel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fcFxPortBbCreditModel.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortBbCreditModel.setDescription("This object identifies the BB_Credit model used by the FxPort.")
_FcFeError_ObjectIdentity = ObjectIdentity
fcFeError = _FcFeError_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 1, 3)
)
_FcFxPortErrorTable_Object = MibTable
fcFxPortErrorTable = _FcFxPortErrorTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1)
)
if mibBuilder.loadTexts:
    fcFxPortErrorTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortErrorTable.setDescription("A table that contains, one entry for each FxPort, counters that record the numbers of errors detected.")
_FcFxPortErrorEntry_Object = MibTableRow
fcFxPortErrorEntry = _FcFxPortErrorEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    fcFxPortErrorEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortErrorEntry.setDescription("An entry containing error counters of a FxPort.")
_FcFxPortLinkFailures_Type = Counter32
_FcFxPortLinkFailures_Object = MibTableColumn
fcFxPortLinkFailures = _FcFxPortLinkFailures_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 1),
    _FcFxPortLinkFailures_Type()
)
fcFxPortLinkFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortLinkFailures.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortLinkFailures.setDescription("The number of link failures detected by this FxPort.")
_FcFxPortSyncLosses_Type = Counter32
_FcFxPortSyncLosses_Object = MibTableColumn
fcFxPortSyncLosses = _FcFxPortSyncLosses_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 2),
    _FcFxPortSyncLosses_Type()
)
fcFxPortSyncLosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortSyncLosses.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortSyncLosses.setDescription("The number of loss of synchronization detected by the FxPort.")
_FcFxPortSigLosses_Type = Counter32
_FcFxPortSigLosses_Object = MibTableColumn
fcFxPortSigLosses = _FcFxPortSigLosses_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 3),
    _FcFxPortSigLosses_Type()
)
fcFxPortSigLosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortSigLosses.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortSigLosses.setDescription("The number of loss of signal detected by the FxPort.")
_FcFxPortPrimSeqProtoErrors_Type = Counter32
_FcFxPortPrimSeqProtoErrors_Object = MibTableColumn
fcFxPortPrimSeqProtoErrors = _FcFxPortPrimSeqProtoErrors_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 4),
    _FcFxPortPrimSeqProtoErrors_Type()
)
fcFxPortPrimSeqProtoErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortPrimSeqProtoErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortPrimSeqProtoErrors.setDescription("The number of primitive sequence protocol errors detected by the FxPort.")
_FcFxPortInvalidTxWords_Type = Counter32
_FcFxPortInvalidTxWords_Object = MibTableColumn
fcFxPortInvalidTxWords = _FcFxPortInvalidTxWords_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 5),
    _FcFxPortInvalidTxWords_Type()
)
fcFxPortInvalidTxWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortInvalidTxWords.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortInvalidTxWords.setDescription("The number of invalid transmission word detected by the FxPort.")
_FcFxPortInvalidCrcs_Type = Counter32
_FcFxPortInvalidCrcs_Object = MibTableColumn
fcFxPortInvalidCrcs = _FcFxPortInvalidCrcs_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 6),
    _FcFxPortInvalidCrcs_Type()
)
fcFxPortInvalidCrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortInvalidCrcs.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortInvalidCrcs.setDescription("The number of invalid CRC detected by this FxPort.")
_FcFxPortDelimiterErrors_Type = Counter32
_FcFxPortDelimiterErrors_Object = MibTableColumn
fcFxPortDelimiterErrors = _FcFxPortDelimiterErrors_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 7),
    _FcFxPortDelimiterErrors_Type()
)
fcFxPortDelimiterErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortDelimiterErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortDelimiterErrors.setDescription("The number of Delimiter Errors detected by this FxPort.")
_FcFxPortAddressIdErrors_Type = Counter32
_FcFxPortAddressIdErrors_Object = MibTableColumn
fcFxPortAddressIdErrors = _FcFxPortAddressIdErrors_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 8),
    _FcFxPortAddressIdErrors_Type()
)
fcFxPortAddressIdErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortAddressIdErrors.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortAddressIdErrors.setDescription("The number of address identifier errors detected by this FxPort.")
_FcFxPortLinkResetIns_Type = Counter32
_FcFxPortLinkResetIns_Object = MibTableColumn
fcFxPortLinkResetIns = _FcFxPortLinkResetIns_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 9),
    _FcFxPortLinkResetIns_Type()
)
fcFxPortLinkResetIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortLinkResetIns.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortLinkResetIns.setDescription("The number of Link Reset Protocol received by this FxPort from the attached NxPort.")
_FcFxPortLinkResetOuts_Type = Counter32
_FcFxPortLinkResetOuts_Object = MibTableColumn
fcFxPortLinkResetOuts = _FcFxPortLinkResetOuts_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 10),
    _FcFxPortLinkResetOuts_Type()
)
fcFxPortLinkResetOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortLinkResetOuts.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortLinkResetOuts.setDescription("The number of Link Reset Protocol issued by this FxPort to the attached NxPort.")
_FcFxPortOlsIns_Type = Counter32
_FcFxPortOlsIns_Object = MibTableColumn
fcFxPortOlsIns = _FcFxPortOlsIns_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 11),
    _FcFxPortOlsIns_Type()
)
fcFxPortOlsIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortOlsIns.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortOlsIns.setDescription("The number of Offline Sequence received by this FxPort.")
_FcFxPortOlsOuts_Type = Counter32
_FcFxPortOlsOuts_Object = MibTableColumn
fcFxPortOlsOuts = _FcFxPortOlsOuts_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 3, 1, 1, 12),
    _FcFxPortOlsOuts_Type()
)
fcFxPortOlsOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortOlsOuts.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortOlsOuts.setDescription("The number of Offline Sequence issued by this FxPort.")
_FcFeAccounting_ObjectIdentity = ObjectIdentity
fcFeAccounting = _FcFeAccounting_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 1, 4)
)
_FcFxPortC1AccountingTable_Object = MibTable
fcFxPortC1AccountingTable = _FcFxPortC1AccountingTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1)
)
if mibBuilder.loadTexts:
    fcFxPortC1AccountingTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1AccountingTable.setDescription("A table that contains, one entry for each FxPort in the Fabric Element, Class 1 accounting information recorded since the management agent has re-initialized.")
_FcFxPortC1AccountingEntry_Object = MibTableRow
fcFxPortC1AccountingEntry = _FcFxPortC1AccountingEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1)
)
if mibBuilder.loadTexts:
    fcFxPortC1AccountingEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1AccountingEntry.setDescription("An entry containing Class 1 accounting information for each FxPort.")
_FcFxPortC1InFrames_Type = Counter32
_FcFxPortC1InFrames_Object = MibTableColumn
fcFxPortC1InFrames = _FcFxPortC1InFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 1),
    _FcFxPortC1InFrames_Type()
)
fcFxPortC1InFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1InFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1InFrames.setDescription("The number of Class 1 frames (other than Class 1 connect- request) received by this FxPort from its attached NxPort.")
_FcFxPortC1OutFrames_Type = Counter32
_FcFxPortC1OutFrames_Object = MibTableColumn
fcFxPortC1OutFrames = _FcFxPortC1OutFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 2),
    _FcFxPortC1OutFrames_Type()
)
fcFxPortC1OutFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1OutFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1OutFrames.setDescription("The number of Class 1 frames (other than Class 1 connect- request) delivered through this FxPort to its attached NxPort.")
_FcFxPortC1InOctets_Type = Counter32
_FcFxPortC1InOctets_Object = MibTableColumn
fcFxPortC1InOctets = _FcFxPortC1InOctets_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 3),
    _FcFxPortC1InOctets_Type()
)
fcFxPortC1InOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1InOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1InOctets.setDescription("The number of Class 1 frame octets, including the frame delimiters, received by this FxPort from its attached NxPort.")
_FcFxPortC1OutOctets_Type = Counter32
_FcFxPortC1OutOctets_Object = MibTableColumn
fcFxPortC1OutOctets = _FcFxPortC1OutOctets_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 4),
    _FcFxPortC1OutOctets_Type()
)
fcFxPortC1OutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1OutOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1OutOctets.setDescription("The number of Class 1 frame octets, including the frame delimiters, delivered through this FxPort its attached NxPort.")
_FcFxPortC1Discards_Type = Counter32
_FcFxPortC1Discards_Object = MibTableColumn
fcFxPortC1Discards = _FcFxPortC1Discards_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 5),
    _FcFxPortC1Discards_Type()
)
fcFxPortC1Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1Discards.setDescription("The number of Class 1 frames discarded by this FxPort.")
_FcFxPortC1FbsyFrames_Type = Counter32
_FcFxPortC1FbsyFrames_Object = MibTableColumn
fcFxPortC1FbsyFrames = _FcFxPortC1FbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 6),
    _FcFxPortC1FbsyFrames_Type()
)
fcFxPortC1FbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1FbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1FbsyFrames.setDescription("The number of F_BSY frames generated by this FxPort against Class 1 connect-request.")
_FcFxPortC1FrjtFrames_Type = Counter32
_FcFxPortC1FrjtFrames_Object = MibTableColumn
fcFxPortC1FrjtFrames = _FcFxPortC1FrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 7),
    _FcFxPortC1FrjtFrames_Type()
)
fcFxPortC1FrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1FrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1FrjtFrames.setDescription("The number of F_RJT frames generated by this FxPort against Class 1 connect-request.")
_FcFxPortC1InConnections_Type = Counter32
_FcFxPortC1InConnections_Object = MibTableColumn
fcFxPortC1InConnections = _FcFxPortC1InConnections_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 8),
    _FcFxPortC1InConnections_Type()
)
fcFxPortC1InConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1InConnections.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1InConnections.setDescription("The number of Class 1 connections successfully established in which the attached NxPort is the source of the connect- request.")
_FcFxPortC1OutConnections_Type = Counter32
_FcFxPortC1OutConnections_Object = MibTableColumn
fcFxPortC1OutConnections = _FcFxPortC1OutConnections_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 9),
    _FcFxPortC1OutConnections_Type()
)
fcFxPortC1OutConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1OutConnections.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1OutConnections.setDescription("The number of Class 1 connections successfully established in which the attached NxPort is the destination of the connect-request.")
_FcFxPortC1ConnTime_Type = MilliSeconds
_FcFxPortC1ConnTime_Object = MibTableColumn
fcFxPortC1ConnTime = _FcFxPortC1ConnTime_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 1, 1, 10),
    _FcFxPortC1ConnTime_Type()
)
fcFxPortC1ConnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC1ConnTime.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC1ConnTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    fcFxPortC1ConnTime.setDescription("The cumulative time that this FxPort has been engaged in Class 1 connection. The amount of time is counted from after a connect-request has been accepted until the connection is disengaged, either by an EOFdt or Link Reset.")
_FcFxPortC2AccountingTable_Object = MibTable
fcFxPortC2AccountingTable = _FcFxPortC2AccountingTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2)
)
if mibBuilder.loadTexts:
    fcFxPortC2AccountingTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2AccountingTable.setDescription("A table that contains, one entry for each FxPort in the Fabric Element, Class 2 accounting information recorded since the management agent has re-initialized.")
_FcFxPortC2AccountingEntry_Object = MibTableRow
fcFxPortC2AccountingEntry = _FcFxPortC2AccountingEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1)
)
if mibBuilder.loadTexts:
    fcFxPortC2AccountingEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2AccountingEntry.setDescription("An entry containing Class 2 accounting information for each FxPort.")
_FcFxPortC2InFrames_Type = Counter32
_FcFxPortC2InFrames_Object = MibTableColumn
fcFxPortC2InFrames = _FcFxPortC2InFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 1),
    _FcFxPortC2InFrames_Type()
)
fcFxPortC2InFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2InFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2InFrames.setDescription("The number of Class 2 frames received by this FxPort from its attached NxPort.")
_FcFxPortC2OutFrames_Type = Counter32
_FcFxPortC2OutFrames_Object = MibTableColumn
fcFxPortC2OutFrames = _FcFxPortC2OutFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 2),
    _FcFxPortC2OutFrames_Type()
)
fcFxPortC2OutFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2OutFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2OutFrames.setDescription("The number of Class 2 frames delivered through this FxPort to its attached NxPort.")
_FcFxPortC2InOctets_Type = Counter32
_FcFxPortC2InOctets_Object = MibTableColumn
fcFxPortC2InOctets = _FcFxPortC2InOctets_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 3),
    _FcFxPortC2InOctets_Type()
)
fcFxPortC2InOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2InOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2InOctets.setDescription("The number of Class 2 frame octets, including the frame delimiters, received by this FxPort from its attached NxPort.")
_FcFxPortC2OutOctets_Type = Counter32
_FcFxPortC2OutOctets_Object = MibTableColumn
fcFxPortC2OutOctets = _FcFxPortC2OutOctets_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 4),
    _FcFxPortC2OutOctets_Type()
)
fcFxPortC2OutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2OutOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2OutOctets.setDescription("The number of Class 2 frame octets, including the frame delimiters, delivered through this FxPort to its attached NxPort.")
_FcFxPortC2Discards_Type = Counter32
_FcFxPortC2Discards_Object = MibTableColumn
fcFxPortC2Discards = _FcFxPortC2Discards_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 5),
    _FcFxPortC2Discards_Type()
)
fcFxPortC2Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2Discards.setDescription("The number of Class 2 frames discarded by this FxPort.")
_FcFxPortC2FbsyFrames_Type = Counter32
_FcFxPortC2FbsyFrames_Object = MibTableColumn
fcFxPortC2FbsyFrames = _FcFxPortC2FbsyFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 6),
    _FcFxPortC2FbsyFrames_Type()
)
fcFxPortC2FbsyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2FbsyFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2FbsyFrames.setDescription("The number of F_BSY frames generated by this FxPort against Class 2 frames.")
_FcFxPortC2FrjtFrames_Type = Counter32
_FcFxPortC2FrjtFrames_Object = MibTableColumn
fcFxPortC2FrjtFrames = _FcFxPortC2FrjtFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 2, 1, 7),
    _FcFxPortC2FrjtFrames_Type()
)
fcFxPortC2FrjtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC2FrjtFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC2FrjtFrames.setDescription("The number of F_RJT frames generated by this FxPort against Class 2 frames.")
_FcFxPortC3AccountingTable_Object = MibTable
fcFxPortC3AccountingTable = _FcFxPortC3AccountingTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3)
)
if mibBuilder.loadTexts:
    fcFxPortC3AccountingTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3AccountingTable.setDescription("A table that contains, one entry for each FxPort in the Fabric Element, Class 3 accounting information recorded since the management agent has re-initialized.")
_FcFxPortC3AccountingEntry_Object = MibTableRow
fcFxPortC3AccountingEntry = _FcFxPortC3AccountingEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    fcFxPortC3AccountingEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3AccountingEntry.setDescription("An entry containing Class 3 accounting information for each FxPort.")
_FcFxPortC3InFrames_Type = Counter32
_FcFxPortC3InFrames_Object = MibTableColumn
fcFxPortC3InFrames = _FcFxPortC3InFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3, 1, 1),
    _FcFxPortC3InFrames_Type()
)
fcFxPortC3InFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC3InFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3InFrames.setDescription("The number of Class 3 frames received by this FxPort from its attached NxPort.")
_FcFxPortC3OutFrames_Type = Counter32
_FcFxPortC3OutFrames_Object = MibTableColumn
fcFxPortC3OutFrames = _FcFxPortC3OutFrames_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3, 1, 2),
    _FcFxPortC3OutFrames_Type()
)
fcFxPortC3OutFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC3OutFrames.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3OutFrames.setDescription("The number of Class 3 frames delivered through this FxPort to its attached NxPort.")
_FcFxPortC3InOctets_Type = Counter32
_FcFxPortC3InOctets_Object = MibTableColumn
fcFxPortC3InOctets = _FcFxPortC3InOctets_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3, 1, 3),
    _FcFxPortC3InOctets_Type()
)
fcFxPortC3InOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC3InOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3InOctets.setDescription("The number of Class 3 frame octets, including the frame delimiters, received by this FxPort from its attached NxPort.")
_FcFxPortC3OutOctets_Type = Counter32
_FcFxPortC3OutOctets_Object = MibTableColumn
fcFxPortC3OutOctets = _FcFxPortC3OutOctets_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3, 1, 4),
    _FcFxPortC3OutOctets_Type()
)
fcFxPortC3OutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC3OutOctets.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3OutOctets.setDescription("The number of Class 3 frame octets, including the frame delimiters, delivered through this FxPort to its attached NxPort.")
_FcFxPortC3Discards_Type = Counter32
_FcFxPortC3Discards_Object = MibTableColumn
fcFxPortC3Discards = _FcFxPortC3Discards_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 4, 3, 1, 5),
    _FcFxPortC3Discards_Type()
)
fcFxPortC3Discards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortC3Discards.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortC3Discards.setDescription("The number of Class 3 frames discarded by this FxPort.")
_FcFeCapabilities_ObjectIdentity = ObjectIdentity
fcFeCapabilities = _FcFeCapabilities_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 1, 5)
)
_FcFxPortCapTable_Object = MibTable
fcFxPortCapTable = _FcFxPortCapTable_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1)
)
if mibBuilder.loadTexts:
    fcFxPortCapTable.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapTable.setDescription("A table that contains, one entry for each FxPort, the capabilities of the port within the Fabric Element.")
_FcFxPortCapEntry_Object = MibTableRow
fcFxPortCapEntry = _FcFxPortCapEntry_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1)
)
if mibBuilder.loadTexts:
    fcFxPortCapEntry.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapEntry.setDescription("An entry containing the Cap of a FxPort.")
_FcFxPortCapFcphVersionHigh_Type = FcphVersion
_FcFxPortCapFcphVersionHigh_Object = MibTableColumn
fcFxPortCapFcphVersionHigh = _FcFxPortCapFcphVersionHigh_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 1),
    _FcFxPortCapFcphVersionHigh_Type()
)
fcFxPortCapFcphVersionHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapFcphVersionHigh.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapFcphVersionHigh.setDescription("The highest or most recent version of FC-PH that the FxPort is capable of supporting.")
_FcFxPortCapFcphVersionLow_Type = FcphVersion
_FcFxPortCapFcphVersionLow_Object = MibTableColumn
fcFxPortCapFcphVersionLow = _FcFxPortCapFcphVersionLow_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 2),
    _FcFxPortCapFcphVersionLow_Type()
)
fcFxPortCapFcphVersionLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapFcphVersionLow.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapFcphVersionLow.setDescription("The lowest or earliest version of FC-PH that the FxPort is capable of supporting.")
_FcFxPortCapBbCreditMax_Type = FcBbCredit
_FcFxPortCapBbCreditMax_Object = MibTableColumn
fcFxPortCapBbCreditMax = _FcFxPortCapBbCreditMax_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 3),
    _FcFxPortCapBbCreditMax_Type()
)
fcFxPortCapBbCreditMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapBbCreditMax.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapBbCreditMax.setUnits("buffers")
if mibBuilder.loadTexts:
    fcFxPortCapBbCreditMax.setDescription("The maximum number of receive buffers available for holding Class 1 connect-request, Class 2 or Class 3 frames from the attached NxPort.")
_FcFxPortCapBbCreditMin_Type = FcBbCredit
_FcFxPortCapBbCreditMin_Object = MibTableColumn
fcFxPortCapBbCreditMin = _FcFxPortCapBbCreditMin_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 4),
    _FcFxPortCapBbCreditMin_Type()
)
fcFxPortCapBbCreditMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapBbCreditMin.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapBbCreditMin.setUnits("buffers")
if mibBuilder.loadTexts:
    fcFxPortCapBbCreditMin.setDescription("The minimum number of receive buffers available for holding Class 1 connect-request, Class 2 or Class 3 frames from the attached NxPort.")
_FcFxPortCapRxDataFieldSizeMax_Type = FcRxDataFieldSize
_FcFxPortCapRxDataFieldSizeMax_Object = MibTableColumn
fcFxPortCapRxDataFieldSizeMax = _FcFxPortCapRxDataFieldSizeMax_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 5),
    _FcFxPortCapRxDataFieldSizeMax_Type()
)
fcFxPortCapRxDataFieldSizeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapRxDataFieldSizeMax.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapRxDataFieldSizeMax.setUnits("bytes")
if mibBuilder.loadTexts:
    fcFxPortCapRxDataFieldSizeMax.setDescription("The maximum size in bytes of the Data Field in a frame that the FxPort is capable of receiving from its attached NxPort.")
_FcFxPortCapRxDataFieldSizeMin_Type = FcRxDataFieldSize
_FcFxPortCapRxDataFieldSizeMin_Object = MibTableColumn
fcFxPortCapRxDataFieldSizeMin = _FcFxPortCapRxDataFieldSizeMin_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 6),
    _FcFxPortCapRxDataFieldSizeMin_Type()
)
fcFxPortCapRxDataFieldSizeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapRxDataFieldSizeMin.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapRxDataFieldSizeMin.setUnits("bytes")
if mibBuilder.loadTexts:
    fcFxPortCapRxDataFieldSizeMin.setDescription("The minimum size in bytes of the Data Field in a frame that the FxPort is capable of receiving from its attached NxPort.")
_FcFxPortCapCos_Type = FcCosCap
_FcFxPortCapCos_Object = MibTableColumn
fcFxPortCapCos = _FcFxPortCapCos_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 7),
    _FcFxPortCapCos_Type()
)
fcFxPortCapCos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapCos.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapCos.setDescription("A value indicating the set of Classes of Service that the FxPort is capable of supporting.")
_FcFxPortCapIntermix_Type = TruthValue
_FcFxPortCapIntermix_Object = MibTableColumn
fcFxPortCapIntermix = _FcFxPortCapIntermix_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 8),
    _FcFxPortCapIntermix_Type()
)
fcFxPortCapIntermix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapIntermix.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapIntermix.setDescription("A flag indicating whether or not the FxPort is capable of supporting the intermixing of Class 2 and Class 3 frames during a Class 1 connection. This flag is only valid if the port is capable of supporting Class 1 service.")
_FcFxPortCapStackedConnMode_Type = FcStackedConnMode
_FcFxPortCapStackedConnMode_Object = MibTableColumn
fcFxPortCapStackedConnMode = _FcFxPortCapStackedConnMode_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 9),
    _FcFxPortCapStackedConnMode_Type()
)
fcFxPortCapStackedConnMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapStackedConnMode.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapStackedConnMode.setDescription("A value indicating the mode of Stacked Connect request that the FxPort is capable of supporting.")
_FcFxPortCapClass2SeqDeliv_Type = TruthValue
_FcFxPortCapClass2SeqDeliv_Object = MibTableColumn
fcFxPortCapClass2SeqDeliv = _FcFxPortCapClass2SeqDeliv_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 10),
    _FcFxPortCapClass2SeqDeliv_Type()
)
fcFxPortCapClass2SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapClass2SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapClass2SeqDeliv.setDescription("A flag indicating whether or not the FxPort is capable of supporting Class 2 Sequential Delivery.")
_FcFxPortCapClass3SeqDeliv_Type = TruthValue
_FcFxPortCapClass3SeqDeliv_Object = MibTableColumn
fcFxPortCapClass3SeqDeliv = _FcFxPortCapClass3SeqDeliv_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 11),
    _FcFxPortCapClass3SeqDeliv_Type()
)
fcFxPortCapClass3SeqDeliv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapClass3SeqDeliv.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapClass3SeqDeliv.setDescription("A flag indicating whether or not the FxPort is capable of supporting Class 3 Sequential Delivery.")
_FcFxPortCapHoldTimeMax_Type = MicroSeconds
_FcFxPortCapHoldTimeMax_Object = MibTableColumn
fcFxPortCapHoldTimeMax = _FcFxPortCapHoldTimeMax_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 12),
    _FcFxPortCapHoldTimeMax_Type()
)
fcFxPortCapHoldTimeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapHoldTimeMax.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapHoldTimeMax.setUnits("microseconds")
if mibBuilder.loadTexts:
    fcFxPortCapHoldTimeMax.setDescription("The maximum holding time (in microseconds) that the FxPort is capable of supporting.")
_FcFxPortCapHoldTimeMin_Type = MicroSeconds
_FcFxPortCapHoldTimeMin_Object = MibTableColumn
fcFxPortCapHoldTimeMin = _FcFxPortCapHoldTimeMin_Object(
    (1, 3, 6, 1, 2, 1, 75, 1, 5, 1, 1, 13),
    _FcFxPortCapHoldTimeMin_Type()
)
fcFxPortCapHoldTimeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fcFxPortCapHoldTimeMin.setStatus("current")
if mibBuilder.loadTexts:
    fcFxPortCapHoldTimeMin.setUnits("microseconds")
if mibBuilder.loadTexts:
    fcFxPortCapHoldTimeMin.setDescription("The minimum holding time (in microseconds) that the FxPort is capable of supporting.")
_FcFeMIBConformance_ObjectIdentity = ObjectIdentity
fcFeMIBConformance = _FcFeMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 2)
)
_FcFeMIBCompliances_ObjectIdentity = ObjectIdentity
fcFeMIBCompliances = _FcFeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 2, 1)
)
_FcFeMIBGroups_ObjectIdentity = ObjectIdentity
fcFeMIBGroups = _FcFeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 75, 2, 2)
)
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortStatusEntry")
)
fcFxPortStatusEntry.setIndexNames(*fcFxPortEntry.getIndexNames())
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortPhysEntry")
)
fcFxPortPhysEntry.setIndexNames(*fcFxPortEntry.getIndexNames())
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortErrorEntry")
)
fcFxPortErrorEntry.setIndexNames(*fcFxPortEntry.getIndexNames())
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortC1AccountingEntry")
)
fcFxPortC1AccountingEntry.setIndexNames(*fcFxPortEntry.getIndexNames())
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortC2AccountingEntry")
)
fcFxPortC2AccountingEntry.setIndexNames(*fcFxPortEntry.getIndexNames())
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortC3AccountingEntry")
)
fcFxPortC3AccountingEntry.setIndexNames(*fcFxPortEntry.getIndexNames())
fcFxPortEntry.registerAugmentions(
    ("FIBRE-CHANNEL-FE-MIB",
     "fcFxPortCapEntry")
)
fcFxPortCapEntry.setIndexNames(*fcFxPortEntry.getIndexNames())

# Managed Objects groups

fcFeConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 1)
)
fcFeConfigGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFeFabricName"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeElementName"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleCapacity"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleDescr"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleObjectID"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleOperStatus"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleLastChange"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleFxPortCapacity"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeModuleName"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortName"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortFcphVersionHigh"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortFcphVersionLow"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortBbCredit"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortRxBufSize"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortRatov"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortEdtov"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCosSupported"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortIntermixSupported"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortStackedConnMode"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortClass2SeqDeliv"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortClass3SeqDeliv"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortHoldTime"))
)
if mibBuilder.loadTexts:
    fcFeConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeConfigGroup.setDescription("A collection of objects providing the configuration and service parameters of the Fabric Element, the modules, and FxPorts.")

fcFeStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 2)
)
fcFeStatusGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFxPortID"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortBbCreditAvailable"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortOperMode"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortAdminMode"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortPhysAdminStatus"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortPhysOperStatus"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortPhysLastChange"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortPhysRttov"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortFcphVersionAgreed"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortNxPortBbCredit"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortNxPortRxDataFieldSize"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCosSuppAgreed"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortIntermixSuppAgreed"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortStackedConnModeAgreed"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortClass2SeqDelivAgreed"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortClass3SeqDelivAgreed"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortNxPortName"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortConnectedNxPort"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortBbCreditModel"))
)
if mibBuilder.loadTexts:
    fcFeStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeStatusGroup.setDescription("A collection of objects providing the operational status and established service parameters for the Fabric Element and the attached NxPorts.")

fcFeErrorGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 3)
)
fcFeErrorGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFxPortLinkFailures"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortSyncLosses"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortSigLosses"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortPrimSeqProtoErrors"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortInvalidTxWords"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortInvalidCrcs"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortDelimiterErrors"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortAddressIdErrors"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortLinkResetIns"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortLinkResetOuts"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortOlsIns"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortOlsOuts"))
)
if mibBuilder.loadTexts:
    fcFeErrorGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeErrorGroup.setDescription("A collection of objects providing various error statistics detected by the FxPorts.")

fcFeClass1AccountingGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 4)
)
fcFeClass1AccountingGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1InFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1OutFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1InOctets"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1OutOctets"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1Discards"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1FbsyFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1FrjtFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1InConnections"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1OutConnections"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC1ConnTime"))
)
if mibBuilder.loadTexts:
    fcFeClass1AccountingGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeClass1AccountingGroup.setDescription("A collection of objects providing various class 1 performance statistics detected by the FxPorts.")

fcFeClass2AccountingGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 5)
)
fcFeClass2AccountingGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2InFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2OutFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2InOctets"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2OutOctets"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2Discards"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2FbsyFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC2FrjtFrames"))
)
if mibBuilder.loadTexts:
    fcFeClass2AccountingGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeClass2AccountingGroup.setDescription("A collection of objects providing various class 2 performance statistics detected by the FxPorts.")

fcFeClass3AccountingGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 6)
)
fcFeClass3AccountingGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFxPortC3InFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC3OutFrames"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC3InOctets"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC3OutOctets"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortC3Discards"))
)
if mibBuilder.loadTexts:
    fcFeClass3AccountingGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeClass3AccountingGroup.setDescription("A collection of objects providing various class 3 performance statistics detected by the FxPorts.")

fcFeCapabilitiesGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 75, 2, 2, 7)
)
fcFeCapabilitiesGroup.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapFcphVersionHigh"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapFcphVersionLow"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapBbCreditMax"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapBbCreditMin"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapRxDataFieldSizeMax"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapRxDataFieldSizeMin"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapCos"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapIntermix"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapStackedConnMode"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapClass2SeqDeliv"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapClass3SeqDeliv"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapHoldTimeMax"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFxPortCapHoldTimeMin"))
)
if mibBuilder.loadTexts:
    fcFeCapabilitiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    fcFeCapabilitiesGroup.setDescription("A collection of objects providing the inherent capability of each FxPort within the Fabric Element.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

fcFeMIBMinimumCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 75, 2, 1, 1)
)
fcFeMIBMinimumCompliance.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFeConfigGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeStatusGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeErrorGroup"))
)
if mibBuilder.loadTexts:
    fcFeMIBMinimumCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    fcFeMIBMinimumCompliance.setDescription("The minimum compliance statement for SNMP entities which implement the FIBRE-CHANNEL-FE-MIB.")

fcFeMIBFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 75, 2, 1, 2)
)
fcFeMIBFullCompliance.setObjects(
      *(("FIBRE-CHANNEL-FE-MIB", "fcFeConfigGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeStatusGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeErrorGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeCapabilitiesGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeClass1AccountingGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeClass2AccountingGroup"),
        ("FIBRE-CHANNEL-FE-MIB", "fcFeClass3AccountingGroup"))
)
if mibBuilder.loadTexts:
    fcFeMIBFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    fcFeMIBFullCompliance.setDescription("The full compliance statement for SNMP entities which implement the FIBRE-CHANNEL-FE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "FIBRE-CHANNEL-FE-MIB",
    **{"MilliSeconds": MilliSeconds,
       "MicroSeconds": MicroSeconds,
       "FcNameId": FcNameId,
       "FcAddressId": FcAddressId,
       "FcRxDataFieldSize": FcRxDataFieldSize,
       "FcBbCredit": FcBbCredit,
       "FcphVersion": FcphVersion,
       "FcStackedConnMode": FcStackedConnMode,
       "FcCosCap": FcCosCap,
       "FcFeModuleCapacity": FcFeModuleCapacity,
       "FcFeFxPortCapacity": FcFeFxPortCapacity,
       "FcFeModuleIndex": FcFeModuleIndex,
       "FcFeFxPortIndex": FcFeFxPortIndex,
       "FcFeNxPortIndex": FcFeNxPortIndex,
       "FcBbCreditModel": FcBbCreditModel,
       "fcFeMIB": fcFeMIB,
       "fcFeMIBObjects": fcFeMIBObjects,
       "fcFeConfig": fcFeConfig,
       "fcFeFabricName": fcFeFabricName,
       "fcFeElementName": fcFeElementName,
       "fcFeModuleCapacity": fcFeModuleCapacity,
       "fcFeModuleTable": fcFeModuleTable,
       "fcFeModuleEntry": fcFeModuleEntry,
       "fcFeModuleIndex": fcFeModuleIndex,
       "fcFeModuleDescr": fcFeModuleDescr,
       "fcFeModuleObjectID": fcFeModuleObjectID,
       "fcFeModuleOperStatus": fcFeModuleOperStatus,
       "fcFeModuleLastChange": fcFeModuleLastChange,
       "fcFeModuleFxPortCapacity": fcFeModuleFxPortCapacity,
       "fcFeModuleName": fcFeModuleName,
       "fcFxPortTable": fcFxPortTable,
       "fcFxPortEntry": fcFxPortEntry,
       "fcFxPortIndex": fcFxPortIndex,
       "fcFxPortName": fcFxPortName,
       "fcFxPortFcphVersionHigh": fcFxPortFcphVersionHigh,
       "fcFxPortFcphVersionLow": fcFxPortFcphVersionLow,
       "fcFxPortBbCredit": fcFxPortBbCredit,
       "fcFxPortRxBufSize": fcFxPortRxBufSize,
       "fcFxPortRatov": fcFxPortRatov,
       "fcFxPortEdtov": fcFxPortEdtov,
       "fcFxPortCosSupported": fcFxPortCosSupported,
       "fcFxPortIntermixSupported": fcFxPortIntermixSupported,
       "fcFxPortStackedConnMode": fcFxPortStackedConnMode,
       "fcFxPortClass2SeqDeliv": fcFxPortClass2SeqDeliv,
       "fcFxPortClass3SeqDeliv": fcFxPortClass3SeqDeliv,
       "fcFxPortHoldTime": fcFxPortHoldTime,
       "fcFeStatus": fcFeStatus,
       "fcFxPortStatusTable": fcFxPortStatusTable,
       "fcFxPortStatusEntry": fcFxPortStatusEntry,
       "fcFxPortID": fcFxPortID,
       "fcFxPortBbCreditAvailable": fcFxPortBbCreditAvailable,
       "fcFxPortOperMode": fcFxPortOperMode,
       "fcFxPortAdminMode": fcFxPortAdminMode,
       "fcFxPortPhysTable": fcFxPortPhysTable,
       "fcFxPortPhysEntry": fcFxPortPhysEntry,
       "fcFxPortPhysAdminStatus": fcFxPortPhysAdminStatus,
       "fcFxPortPhysOperStatus": fcFxPortPhysOperStatus,
       "fcFxPortPhysLastChange": fcFxPortPhysLastChange,
       "fcFxPortPhysRttov": fcFxPortPhysRttov,
       "fcFxLoginTable": fcFxLoginTable,
       "fcFxLoginEntry": fcFxLoginEntry,
       "fcFxPortNxLoginIndex": fcFxPortNxLoginIndex,
       "fcFxPortFcphVersionAgreed": fcFxPortFcphVersionAgreed,
       "fcFxPortNxPortBbCredit": fcFxPortNxPortBbCredit,
       "fcFxPortNxPortRxDataFieldSize": fcFxPortNxPortRxDataFieldSize,
       "fcFxPortCosSuppAgreed": fcFxPortCosSuppAgreed,
       "fcFxPortIntermixSuppAgreed": fcFxPortIntermixSuppAgreed,
       "fcFxPortStackedConnModeAgreed": fcFxPortStackedConnModeAgreed,
       "fcFxPortClass2SeqDelivAgreed": fcFxPortClass2SeqDelivAgreed,
       "fcFxPortClass3SeqDelivAgreed": fcFxPortClass3SeqDelivAgreed,
       "fcFxPortNxPortName": fcFxPortNxPortName,
       "fcFxPortConnectedNxPort": fcFxPortConnectedNxPort,
       "fcFxPortBbCreditModel": fcFxPortBbCreditModel,
       "fcFeError": fcFeError,
       "fcFxPortErrorTable": fcFxPortErrorTable,
       "fcFxPortErrorEntry": fcFxPortErrorEntry,
       "fcFxPortLinkFailures": fcFxPortLinkFailures,
       "fcFxPortSyncLosses": fcFxPortSyncLosses,
       "fcFxPortSigLosses": fcFxPortSigLosses,
       "fcFxPortPrimSeqProtoErrors": fcFxPortPrimSeqProtoErrors,
       "fcFxPortInvalidTxWords": fcFxPortInvalidTxWords,
       "fcFxPortInvalidCrcs": fcFxPortInvalidCrcs,
       "fcFxPortDelimiterErrors": fcFxPortDelimiterErrors,
       "fcFxPortAddressIdErrors": fcFxPortAddressIdErrors,
       "fcFxPortLinkResetIns": fcFxPortLinkResetIns,
       "fcFxPortLinkResetOuts": fcFxPortLinkResetOuts,
       "fcFxPortOlsIns": fcFxPortOlsIns,
       "fcFxPortOlsOuts": fcFxPortOlsOuts,
       "fcFeAccounting": fcFeAccounting,
       "fcFxPortC1AccountingTable": fcFxPortC1AccountingTable,
       "fcFxPortC1AccountingEntry": fcFxPortC1AccountingEntry,
       "fcFxPortC1InFrames": fcFxPortC1InFrames,
       "fcFxPortC1OutFrames": fcFxPortC1OutFrames,
       "fcFxPortC1InOctets": fcFxPortC1InOctets,
       "fcFxPortC1OutOctets": fcFxPortC1OutOctets,
       "fcFxPortC1Discards": fcFxPortC1Discards,
       "fcFxPortC1FbsyFrames": fcFxPortC1FbsyFrames,
       "fcFxPortC1FrjtFrames": fcFxPortC1FrjtFrames,
       "fcFxPortC1InConnections": fcFxPortC1InConnections,
       "fcFxPortC1OutConnections": fcFxPortC1OutConnections,
       "fcFxPortC1ConnTime": fcFxPortC1ConnTime,
       "fcFxPortC2AccountingTable": fcFxPortC2AccountingTable,
       "fcFxPortC2AccountingEntry": fcFxPortC2AccountingEntry,
       "fcFxPortC2InFrames": fcFxPortC2InFrames,
       "fcFxPortC2OutFrames": fcFxPortC2OutFrames,
       "fcFxPortC2InOctets": fcFxPortC2InOctets,
       "fcFxPortC2OutOctets": fcFxPortC2OutOctets,
       "fcFxPortC2Discards": fcFxPortC2Discards,
       "fcFxPortC2FbsyFrames": fcFxPortC2FbsyFrames,
       "fcFxPortC2FrjtFrames": fcFxPortC2FrjtFrames,
       "fcFxPortC3AccountingTable": fcFxPortC3AccountingTable,
       "fcFxPortC3AccountingEntry": fcFxPortC3AccountingEntry,
       "fcFxPortC3InFrames": fcFxPortC3InFrames,
       "fcFxPortC3OutFrames": fcFxPortC3OutFrames,
       "fcFxPortC3InOctets": fcFxPortC3InOctets,
       "fcFxPortC3OutOctets": fcFxPortC3OutOctets,
       "fcFxPortC3Discards": fcFxPortC3Discards,
       "fcFeCapabilities": fcFeCapabilities,
       "fcFxPortCapTable": fcFxPortCapTable,
       "fcFxPortCapEntry": fcFxPortCapEntry,
       "fcFxPortCapFcphVersionHigh": fcFxPortCapFcphVersionHigh,
       "fcFxPortCapFcphVersionLow": fcFxPortCapFcphVersionLow,
       "fcFxPortCapBbCreditMax": fcFxPortCapBbCreditMax,
       "fcFxPortCapBbCreditMin": fcFxPortCapBbCreditMin,
       "fcFxPortCapRxDataFieldSizeMax": fcFxPortCapRxDataFieldSizeMax,
       "fcFxPortCapRxDataFieldSizeMin": fcFxPortCapRxDataFieldSizeMin,
       "fcFxPortCapCos": fcFxPortCapCos,
       "fcFxPortCapIntermix": fcFxPortCapIntermix,
       "fcFxPortCapStackedConnMode": fcFxPortCapStackedConnMode,
       "fcFxPortCapClass2SeqDeliv": fcFxPortCapClass2SeqDeliv,
       "fcFxPortCapClass3SeqDeliv": fcFxPortCapClass3SeqDeliv,
       "fcFxPortCapHoldTimeMax": fcFxPortCapHoldTimeMax,
       "fcFxPortCapHoldTimeMin": fcFxPortCapHoldTimeMin,
       "fcFeMIBConformance": fcFeMIBConformance,
       "fcFeMIBCompliances": fcFeMIBCompliances,
       "fcFeMIBMinimumCompliance": fcFeMIBMinimumCompliance,
       "fcFeMIBFullCompliance": fcFeMIBFullCompliance,
       "fcFeMIBGroups": fcFeMIBGroups,
       "fcFeConfigGroup": fcFeConfigGroup,
       "fcFeStatusGroup": fcFeStatusGroup,
       "fcFeErrorGroup": fcFeErrorGroup,
       "fcFeClass1AccountingGroup": fcFeClass1AccountingGroup,
       "fcFeClass2AccountingGroup": fcFeClass2AccountingGroup,
       "fcFeClass3AccountingGroup": fcFeClass3AccountingGroup,
       "fcFeCapabilitiesGroup": fcFeCapabilitiesGroup}
)
