# SNMP MIB module (CISCO-OPTICAL-IF-EXTN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OPTICAL-IF-EXTN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:18 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoOpticalIfExtnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66)
)
if mibBuilder.loadTexts:
    ciscoOpticalIfExtnMIB.setRevisions(
        ("2004-11-19 00:00",
         "2003-12-29 00:00",
         "2002-05-23 00:00",
         "2001-04-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoOpticalIfExtnMIB.setLastUpdated("200411190000Z")
if mibBuilder.loadTexts:
    ciscoOpticalIfExtnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOpticalIfExtnMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoOpticalIfExtnMIB.setDescription("A MIB module containing extensions to the IF-MIB for optical interfaces.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CoDwdmFrequency(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000000),
    )

    if mibBuilder.loadTexts:
        description = "The nominal central frequency of one channel in a DWDM system, in GHz."


class CoDwdmFrequencyOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )

    if mibBuilder.loadTexts:
        description = "The nominal central frequency of one channel in a DWDM system, in GHz, or zero. The value zero either indicates that the frequency is unknown, or indicates that this channel is uncolored."


# MIB Managed Objects in the order of their OIDs

_CoIfExtnMIBObjects_ObjectIdentity = ObjectIdentity
coIfExtnMIBObjects = _CoIfExtnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1)
)
_CoIfTypeExtnGroup_ObjectIdentity = ObjectIdentity
coIfTypeExtnGroup = _CoIfTypeExtnGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 1)
)
_CoIfTypeExtnTable_Object = MibTable
coIfTypeExtnTable = _CoIfTypeExtnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 1, 1)
)
if mibBuilder.loadTexts:
    coIfTypeExtnTable.setStatus("current")
if mibBuilder.loadTexts:
    coIfTypeExtnTable.setDescription("This table contains extensions to the ifType object defined in the IF-MIB for optical interfaces.")
_CoIfTypeExtnEntry_Object = MibTableRow
coIfTypeExtnEntry = _CoIfTypeExtnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 1, 1, 1)
)
coIfTypeExtnEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coIfTypeExtnEntry.setStatus("current")
if mibBuilder.loadTexts:
    coIfTypeExtnEntry.setDescription("An entry contains extensions to the ifType object defined in the IF-MIB for one optical interface.")


class _CoIfTypeExtn_Type(Integer32):
    """Custom type coIfTypeExtn based on Integer32"""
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
              11)
        )
    )
    namedValues = NamedValues(
        *(("opticalTransponder", 1),
          ("wdmTransport", 2),
          ("wdmChannel", 3),
          ("wdmChannelGroup", 4),
          ("wavelengthTransport", 5),
          ("ethernetPhy", 6),
          ("esconPhy", 7),
          ("gigabitPhy", 8),
          ("twoGigabitPhy", 9),
          ("sonetPhy", 10),
          ("multiRate", 11))
    )


_CoIfTypeExtn_Type.__name__ = "Integer32"
_CoIfTypeExtn_Object = MibTableColumn
coIfTypeExtn = _CoIfTypeExtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 1, 1, 1, 1),
    _CoIfTypeExtn_Type()
)
coIfTypeExtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coIfTypeExtn.setStatus("current")
if mibBuilder.loadTexts:
    coIfTypeExtn.setDescription("This object indicates the type of an optical interface, when the type is not specified in the ifType object in the IF-MIB, i.e., when the ifType object is set to 'other'. The value 'opticalTransponder' represents an optoelectronic interface that relays signals of various physical layer protocols. The interface may be capable of pulse shaping and retiming. The interface may be capable of monitoring various physical layer protocols. The interface may emit signals that are colored (e.g. one channel in a DWDM system) or uncolored (i.e., for single channel interfaces). The value 'wdmTransport' indicates an optical interface that carries multiple wavelengths. The value 'wdmChannel' indicates an interface sub-layer above 'wdmTransport' representing a single wavelength. The value 'wdmChannelGroup' indicates an interface sub-layer above 'wdmTransport' representing a wavelength division multiplexed group of wavelengths. The value 'wavelengthTransport' indicates an optical interface that carries a single wavelength. The value 'ethernetPhy' indicates an interface that implements the physical layer of the Ethernet protocol. The value 'esconPhy' indicates an interface that implements the physical layer of ESCON. The value 'gigabitPhy' indicates an interface that supports the physical layers of both Gigabit Ethernet and Fibre Channel. The value 'twoGigabitPhy' indicates an interface that supports the physical layer of 1x and 2x Fibre Channel. The value 'sonetPhy' indicates an interface that carries the trunk side traffic of eight port multirate muxponder The value 'multiRate' indicates an interface that supports client protocols of eight port multirate muxponder .")
_CoIfWavelengthGroup_ObjectIdentity = ObjectIdentity
coIfWavelengthGroup = _CoIfWavelengthGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 2)
)
_CoIfWavelengthTable_Object = MibTable
coIfWavelengthTable = _CoIfWavelengthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 2, 1)
)
if mibBuilder.loadTexts:
    coIfWavelengthTable.setStatus("current")
if mibBuilder.loadTexts:
    coIfWavelengthTable.setDescription("This table contains wavelength information for optical interfaces.")
_CoIfWavelengthEntry_Object = MibTableRow
coIfWavelengthEntry = _CoIfWavelengthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 2, 1, 1)
)
coIfWavelengthEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coIfWavelengthEntry.setStatus("current")
if mibBuilder.loadTexts:
    coIfWavelengthEntry.setDescription("An entry contains wavelength information for one optical interface.")
_CoIfDwdmFrequency_Type = CoDwdmFrequency
_CoIfDwdmFrequency_Object = MibTableColumn
coIfDwdmFrequency = _CoIfDwdmFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 2, 1, 1, 1),
    _CoIfDwdmFrequency_Type()
)
coIfDwdmFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfDwdmFrequency.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmFrequency.setUnits("GHz")
if mibBuilder.loadTexts:
    coIfDwdmFrequency.setDescription("The nominal central frequency associated with this interface, in GHz. This object is instantiated for interfaces with coIfTypeExtn value of 'wdmChannel' and 'wavelengthTransport'. This object may also be instantiated for optoelectronic interfaces that originate or terminate DWDM wavelengths, including some of the interfaces with coIfTypeExtn value of 'opticalTransponder'.")
_CoIfDwdmChannelGroup_ObjectIdentity = ObjectIdentity
coIfDwdmChannelGroup = _CoIfDwdmChannelGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3)
)
_CoIfDwdmChannelGroupTable_Object = MibTable
coIfDwdmChannelGroupTable = _CoIfDwdmChannelGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3, 3)
)
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupTable.setDescription("This table contains information about interfaces representing groups of DWDM channels. This includes interfaces with coIfTypeExtn value of 'wdmChannelGroup'.")
_CoIfDwdmChannelGroupEntry_Object = MibTableRow
coIfDwdmChannelGroupEntry = _CoIfDwdmChannelGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3, 3, 1)
)
coIfDwdmChannelGroupEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupEntry.setDescription("An entry contains information about one interface that represents a group of DWDM channels. The group can be described as a specified set of DWDM frequencies, or as the group of all DWDM frequencies except for those in a specified set. If a frequency is included in a DWDM channel group, this does not necessarily indicate that there is a signal present at that frequency. It indicates that if a signal is present at that frequency, then that signal is included in this DWDM channel group.")
_CoIfDwdmChannelGroupMinFrequency_Type = CoDwdmFrequency
_CoIfDwdmChannelGroupMinFrequency_Object = MibTableColumn
coIfDwdmChannelGroupMinFrequency = _CoIfDwdmChannelGroupMinFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3, 3, 1, 1),
    _CoIfDwdmChannelGroupMinFrequency_Type()
)
coIfDwdmChannelGroupMinFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupMinFrequency.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupMinFrequency.setUnits("GHz")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupMinFrequency.setDescription("The lowest frequency represented in the bitmap specified in coIfDwdmChannelGroupBitmap, i.e., the frequency represented by bit 0 of octet 1 of coIfDwdmChannelGroupBitmap.")


class _CoIfDwdmChannelGroupSpacing_Type(Unsigned32):
    """Custom type coIfDwdmChannelGroupSpacing based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CoIfDwdmChannelGroupSpacing_Type.__name__ = "Unsigned32"
_CoIfDwdmChannelGroupSpacing_Object = MibTableColumn
coIfDwdmChannelGroupSpacing = _CoIfDwdmChannelGroupSpacing_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3, 3, 1, 2),
    _CoIfDwdmChannelGroupSpacing_Type()
)
coIfDwdmChannelGroupSpacing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupSpacing.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupSpacing.setUnits("GHz")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupSpacing.setDescription("The difference in frequency between successive bits in coIfDwdmChannelGroupBitmap. This is typically the frequency difference between adjacent channels in the DWDM system.")


class _CoIfDwdmChannelGroupBitmapLogic_Type(Integer32):
    """Custom type coIfDwdmChannelGroupBitmapLogic based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("carried", 1),
          ("blocked", 2))
    )


_CoIfDwdmChannelGroupBitmapLogic_Type.__name__ = "Integer32"
_CoIfDwdmChannelGroupBitmapLogic_Object = MibTableColumn
coIfDwdmChannelGroupBitmapLogic = _CoIfDwdmChannelGroupBitmapLogic_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3, 3, 1, 3),
    _CoIfDwdmChannelGroupBitmapLogic_Type()
)
coIfDwdmChannelGroupBitmapLogic.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupBitmapLogic.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupBitmapLogic.setDescription("This object indicates whether coIfDwdmChannelGroupBitmap identifies channels included in the channel group, or whether it identifies channels excluded from the channel group. When the value of this object is 'carried', then the channel group is composed only of those channels for which the value of the corresponding bit in coIfDwdmChannelBitmap is one. When the value of this object is 'blocked', then the channel group is composed of all channels except those for which the value of the corresponding bit in coIfDwdmChannelBitmap is one. Channels that are not identified in coIfDwdmChannelBitmap are included in the channel group.")


class _CoIfDwdmChannelGroupBitmap_Type(OctetString):
    """Custom type coIfDwdmChannelGroupBitmap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CoIfDwdmChannelGroupBitmap_Type.__name__ = "OctetString"
_CoIfDwdmChannelGroupBitmap_Object = MibTableColumn
coIfDwdmChannelGroupBitmap = _CoIfDwdmChannelGroupBitmap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 3, 3, 1, 4),
    _CoIfDwdmChannelGroupBitmap_Type()
)
coIfDwdmChannelGroupBitmap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupBitmap.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupBitmap.setDescription("The DWDM channel bitmap that indicates those channels that are included or excluded (depending on the value of coIfDwdmChannelBitmapLogic) from the DWDM channel group. If a frequency is included in a DWDM channel group, this does not necessarily indicate that there is a signal present at that frequency. It indicates that if a signal is present at that frequency, then that signal is included in this DWDM channel group. Bit zero of octet one corresponds to the lowest channel (representing the frequency identified by coIfDwdmChannelGroupMinFrequency), bit one of octet one corresponds to the lowest plus one channel (representing the frequency obtained by adding the values of coIfDwdmChannelGroupMinFrequency and coIfDwdmChannelGroupSpacing), and so on. When the value of coIfDwdmChannelBitmapLogic is 'carried', then channels included in the channel group will have the corresponding bit set to one in the bitmap. Bits that are set to zero represent channels that are excluded from the channel group. Channels that are not represented in the bitmap are also excluded from the channel group. When the value of coIfDwdmChannelBitmapLogic is 'blocked', then channels excluded from the channel group will have the corresponding bit set to one in the bitmap. Bits that are set to zero represent channels that are included in the channel group. Channels that are not represented in the bitmap are also included in the channel group.")
_CoIfXcvrGroup_ObjectIdentity = ObjectIdentity
coIfXcvrGroup = _CoIfXcvrGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4)
)
_CoIfXcvrTable_Object = MibTable
coIfXcvrTable = _CoIfXcvrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1)
)
if mibBuilder.loadTexts:
    coIfXcvrTable.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrTable.setDescription("This table contains objects to control transceivers (lasers and optical receivers) at optoelectronic interfaces.")
_CoIfXcvrEntry_Object = MibTableRow
coIfXcvrEntry = _CoIfXcvrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1)
)
coIfXcvrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coIfXcvrEntry.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrEntry.setDescription("An entry contains objects for control of a transceiver at an optoelectronic interface.")


class _CoIfXcvrLaserAdminStatus_Type(Integer32):
    """Custom type coIfXcvrLaserAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CoIfXcvrLaserAdminStatus_Type.__name__ = "Integer32"
_CoIfXcvrLaserAdminStatus_Object = MibTableColumn
coIfXcvrLaserAdminStatus = _CoIfXcvrLaserAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 1),
    _CoIfXcvrLaserAdminStatus_Type()
)
coIfXcvrLaserAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLaserAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLaserAdminStatus.setDescription("The desired state of the laser on this interface. This object differs from ifAdminStatus in the IF-MIB, since in some cases setting ifAdminStatus to 'down' causes an alarm indication to be transmitted, rather than shutting down the laser. When this object is set to 'down', ifOperStatus in the IF-MIB goes to the 'down' state, and the laser is shut down. In order to administratively enable an interface, both ifAdminStatus in the IF-MIB and this object must be set to 'up'.")


class _CoIfXcvrLaserOperStatus_Type(Integer32):
    """Custom type coIfXcvrLaserOperStatus based on Integer32"""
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
        *(("transmitting", 1),
          ("degraded", 2),
          ("down", 3),
          ("lscDown", 4),
          ("flcDown", 5),
          ("unknown", 6))
    )


_CoIfXcvrLaserOperStatus_Type.__name__ = "Integer32"
_CoIfXcvrLaserOperStatus_Object = MibTableColumn
coIfXcvrLaserOperStatus = _CoIfXcvrLaserOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 2),
    _CoIfXcvrLaserOperStatus_Type()
)
coIfXcvrLaserOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coIfXcvrLaserOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLaserOperStatus.setDescription("This object indicates the current operational status of the laser on this interface. 'transmitting': The laser is on. 'degraded': The laser is on, but there is a fault that causes it to transmit in a degraded manner. 'down': The laser is shut down, either because of error conditions or because it has been administratively disabled. This state indicates that the laser is shut down due to conditions other than Laser Safety Control or Forward Laser Control. 'lscDown': The laser is shut down due to Laser Safety Control (LSC) mechanisms such as Automatic Laser Shutdown (ALS), i.e., due to a fault in the receive direction at this interface. 'flcDown': The laser is shut down due to Forward Laser Control, i.e., due to a fault on the cross-connected interface. 'unknown': The operational status of the laser cannot be determined. If the value of coIfXcvrLaserAdminStatus is 'down', then this object also indicates 'down'. If coIfXcvrLaserAdminStatus is set to 'up', then the value of this object should change to 'transmitting' if the laser is functioning properly.")
_CoIfXcvrMinLaserFrequency_Type = CoDwdmFrequencyOrZero
_CoIfXcvrMinLaserFrequency_Object = MibTableColumn
coIfXcvrMinLaserFrequency = _CoIfXcvrMinLaserFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 3),
    _CoIfXcvrMinLaserFrequency_Type()
)
coIfXcvrMinLaserFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrMinLaserFrequency.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrMinLaserFrequency.setUnits("GHz")
if mibBuilder.loadTexts:
    coIfXcvrMinLaserFrequency.setDescription("The lowest frequency represented in the bitmap specified in coIfXcvrLaserFrequencyBitmap, i.e., the frequency represented by bit 0 of octet 1 of coIfXcvrLaserFrequencyBitmap. A value of zero signifies that the laser on this interface is uncolored and that coIfXcvrLaserFrequencyBitmap does not apply.")


class _CoIfXcvrLaserFrequencySpacing_Type(Unsigned32):
    """Custom type coIfXcvrLaserFrequencySpacing based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CoIfXcvrLaserFrequencySpacing_Type.__name__ = "Unsigned32"
_CoIfXcvrLaserFrequencySpacing_Object = MibTableColumn
coIfXcvrLaserFrequencySpacing = _CoIfXcvrLaserFrequencySpacing_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 4),
    _CoIfXcvrLaserFrequencySpacing_Type()
)
coIfXcvrLaserFrequencySpacing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLaserFrequencySpacing.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLaserFrequencySpacing.setUnits("GHz")
if mibBuilder.loadTexts:
    coIfXcvrLaserFrequencySpacing.setDescription("The difference in frequency between successive bits in coIfXcvrLaserFrequencyBitmap. This is typically the frequency difference between adjacent channels in the DWDM system.")


class _CoIfXcvrLaserFrequencyBitmap_Type(OctetString):
    """Custom type coIfXcvrLaserFrequencyBitmap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CoIfXcvrLaserFrequencyBitmap_Type.__name__ = "OctetString"
_CoIfXcvrLaserFrequencyBitmap_Object = MibTableColumn
coIfXcvrLaserFrequencyBitmap = _CoIfXcvrLaserFrequencyBitmap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 5),
    _CoIfXcvrLaserFrequencyBitmap_Type()
)
coIfXcvrLaserFrequencyBitmap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coIfXcvrLaserFrequencyBitmap.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLaserFrequencyBitmap.setDescription("This bitmap indicates the DWDM channel frequencies supported by the tunable laser on this interface. Bit zero of octet one corresponds to the lowest channel (representing the frequency identified by coIfXcvrMinLaserFrequency), bit one of octet one corresponds to the lowest plus one channel (representing the frequency obtained by adding the values of coIfXcvrMinLaserFrequency and coIfXcvrMinLaserFrequencySpacing), and so on. The frequencies supported by the tunable laser have the corresponding bit set to one in the bitmap. Bits that are set to zero represent frequencies that are not supported by the tunable laser. The frequencies that are not represented in the bitmap are also not supported by the tunable laser.")


class _CoIfXcvrForwardLaserControl_Type(Integer32):
    """Custom type coIfXcvrForwardLaserControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CoIfXcvrForwardLaserControl_Type.__name__ = "Integer32"
_CoIfXcvrForwardLaserControl_Object = MibTableColumn
coIfXcvrForwardLaserControl = _CoIfXcvrForwardLaserControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 6),
    _CoIfXcvrForwardLaserControl_Type()
)
coIfXcvrForwardLaserControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrForwardLaserControl.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrForwardLaserControl.setDescription("This object is used to enable or disable Forward Laser Control (FLC) on this interface. If Forward Laser Control is enabled, the laser is automatically shut down when the receive direction of the cross-connected interface is in an alarm condition.")


class _CoIfXcvrLaserSafetyControl_Type(Integer32):
    """Custom type coIfXcvrLaserSafetyControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CoIfXcvrLaserSafetyControl_Type.__name__ = "Integer32"
_CoIfXcvrLaserSafetyControl_Object = MibTableColumn
coIfXcvrLaserSafetyControl = _CoIfXcvrLaserSafetyControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 7),
    _CoIfXcvrLaserSafetyControl_Type()
)
coIfXcvrLaserSafetyControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLaserSafetyControl.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLaserSafetyControl.setDescription("This object is used to enable or disable Laser Safety Control (LSC) mechanisms such as Automatic Laser Shutdown (ALS) on this interface. Laser Safety Control mechanisms are used to automatically shutdown the output power of laser transmitters when potentially hazardous conditions such as fiber breaks or unplugged optical connectors are detected.")


class _CoIfXcvrLSCProtocol_Type(Integer32):
    """Custom type coIfXcvrLSCProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("proprietary", 1),
          ("g664", 2))
    )


_CoIfXcvrLSCProtocol_Type.__name__ = "Integer32"
_CoIfXcvrLSCProtocol_Object = MibTableColumn
coIfXcvrLSCProtocol = _CoIfXcvrLSCProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 8),
    _CoIfXcvrLSCProtocol_Type()
)
coIfXcvrLSCProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLSCProtocol.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCProtocol.setReference("ITU-T Recommendation G.664, Optical safety procedures and requirements for optical transport systems, June 1999")
if mibBuilder.loadTexts:
    coIfXcvrLSCProtocol.setDescription("This object identifies the Laser Safety Control protocol that is applied when coIfXcvrLaserSafetyControl is set to 'enable'. 'proprietary': Indicates that the Laser Safety Control protocol is proprietary. 'g664': Indicates the Automatic Laser Shutdown (ALS) protocol specified in ITU-T Recommendation G.664.")


class _CoIfXcvrLSCRestartMode_Type(Integer32):
    """Custom type coIfXcvrLSCRestartMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("automaticRestart", 1),
          ("manualRestart", 2))
    )


_CoIfXcvrLSCRestartMode_Type.__name__ = "Integer32"
_CoIfXcvrLSCRestartMode_Object = MibTableColumn
coIfXcvrLSCRestartMode = _CoIfXcvrLSCRestartMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 9),
    _CoIfXcvrLSCRestartMode_Type()
)
coIfXcvrLSCRestartMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLSCRestartMode.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCRestartMode.setDescription("This object selects the mechanism used to restore transmission after the fiber has been repaired or reconnected. 'automaticRestart': This mode selects automatic restart of the laser by periodically transmitting restart pulses. The period between restart pulse transmissions is specified by coIfXcvrLSCPulseReptitionTime. 'manualRestart': This mode selects manual restart of the laser. After the fiber has been repaired or reconnected, the coIfXcvrLSCManualRestart object should be used to trigger transmission of a restart pulse.")


class _CoIfXcvrLSCManualRestart_Type(Integer32):
    """Custom type coIfXcvrLSCManualRestart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noop", 1),
          ("restart", 2),
          ("restartForTest", 3))
    )


_CoIfXcvrLSCManualRestart_Type.__name__ = "Integer32"
_CoIfXcvrLSCManualRestart_Object = MibTableColumn
coIfXcvrLSCManualRestart = _CoIfXcvrLSCManualRestart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 10),
    _CoIfXcvrLSCManualRestart_Type()
)
coIfXcvrLSCManualRestart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLSCManualRestart.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCManualRestart.setDescription("This object initiates laser activation when the laser is shut down due to Laser Safety Control. When the value is set to 'restart', transmission of a restart pulse of length coIfXcvrLSCPulseLength is triggered. When this object is set to 'restartForTest', transmission of a restart pulse of length coIfXcvrLSCTestPulseLength is triggered. Before setting this object to 'restartForTest', specific care must be taken to assure connectivity to avoid exposure to hazardous optical levels. When the value is set to 'noop', no operation is performed. When read, the value 'noop' is returned. Manual restart can only be activated when the value of coIfXcvrLaserOperStatus is 'lscDown'.")


class _CoIfXcvrLSCPulseLength_Type(Unsigned32):
    """Custom type coIfXcvrLSCPulseLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 20000),
    )


_CoIfXcvrLSCPulseLength_Type.__name__ = "Unsigned32"
_CoIfXcvrLSCPulseLength_Object = MibTableColumn
coIfXcvrLSCPulseLength = _CoIfXcvrLSCPulseLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 11),
    _CoIfXcvrLSCPulseLength_Type()
)
coIfXcvrLSCPulseLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLSCPulseLength.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCPulseLength.setUnits("milliseconds")
if mibBuilder.loadTexts:
    coIfXcvrLSCPulseLength.setDescription("This object specifies the length of restart pulses used to restore transmission when a Laser Safety Control protocol is activated.")


class _CoIfXcvrLSCTestPulseLength_Type(Unsigned32):
    """Custom type coIfXcvrLSCTestPulseLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_CoIfXcvrLSCTestPulseLength_Type.__name__ = "Unsigned32"
_CoIfXcvrLSCTestPulseLength_Object = MibTableColumn
coIfXcvrLSCTestPulseLength = _CoIfXcvrLSCTestPulseLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 12),
    _CoIfXcvrLSCTestPulseLength_Type()
)
coIfXcvrLSCTestPulseLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLSCTestPulseLength.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCTestPulseLength.setUnits("seconds")
if mibBuilder.loadTexts:
    coIfXcvrLSCTestPulseLength.setDescription("This object specifies the length of test restart pulses that are transmitted when coIfXcvrLSCManualRestart is set to 'restartForTest'.")


class _CoIfXcvrLSCPulseRepetitionTime_Type(Unsigned32):
    """Custom type coIfXcvrLSCPulseRepetitionTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_CoIfXcvrLSCPulseRepetitionTime_Type.__name__ = "Unsigned32"
_CoIfXcvrLSCPulseRepetitionTime_Object = MibTableColumn
coIfXcvrLSCPulseRepetitionTime = _CoIfXcvrLSCPulseRepetitionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 1, 4, 1, 1, 13),
    _CoIfXcvrLSCPulseRepetitionTime_Type()
)
coIfXcvrLSCPulseRepetitionTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coIfXcvrLSCPulseRepetitionTime.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCPulseRepetitionTime.setUnits("seconds")
if mibBuilder.loadTexts:
    coIfXcvrLSCPulseRepetitionTime.setDescription("This object specifies the delay interval between transmissions of restart pulses, when coIfXcvrLSCRestartMode is set to 'automaticRestart' and coIfXcvrLaserOperStatus indicates 'lscDown'.")
_CoIfExtnMIBConformance_ObjectIdentity = ObjectIdentity
coIfExtnMIBConformance = _CoIfExtnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3)
)
_CoIfExtnMIBCompliances_ObjectIdentity = ObjectIdentity
coIfExtnMIBCompliances = _CoIfExtnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 1)
)
_CoIfExtnMIBGroups_ObjectIdentity = ObjectIdentity
coIfExtnMIBGroups = _CoIfExtnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2)
)

# Managed Objects groups

coIfTypeExtnMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2, 1)
)
coIfTypeExtnMIBGroup.setObjects(
    ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfTypeExtn")
)
if mibBuilder.loadTexts:
    coIfTypeExtnMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    coIfTypeExtnMIBGroup.setDescription("A collection of managed objects providing extensions to the interface type information found in the IF-MIB.")

coIfWavelengthMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2, 2)
)
coIfWavelengthMIBGroup.setObjects(
    ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmFrequency")
)
if mibBuilder.loadTexts:
    coIfWavelengthMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    coIfWavelengthMIBGroup.setDescription("A collection of managed objects providing information about the wavelength or frequency of optical interfaces.")

coIfDwdmChannelGroupMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2, 3)
)
coIfDwdmChannelGroupMIBGroup.setObjects(
      *(("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmChannelGroupMinFrequency"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmChannelGroupSpacing"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmChannelGroupBitmapLogic"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmChannelGroupBitmap"))
)
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    coIfDwdmChannelGroupMIBGroup.setDescription("A collection of managed objects providing information about DWDM channel groups.")

coIfXcvrBaseMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2, 4)
)
coIfXcvrBaseMIBGroup.setObjects(
      *(("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLaserAdminStatus"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLaserOperStatus"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrForwardLaserControl"))
)
if mibBuilder.loadTexts:
    coIfXcvrBaseMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrBaseMIBGroup.setDescription("A collection of managed objects for control of transceivers (lasers and optical receivers) at optoelectronic interfaces.")

coIfXcvrTunableLaserMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2, 5)
)
coIfXcvrTunableLaserMIBGroup.setObjects(
      *(("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrMinLaserFrequency"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLaserFrequencySpacing"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLaserFrequencyBitmap"))
)
if mibBuilder.loadTexts:
    coIfXcvrTunableLaserMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrTunableLaserMIBGroup.setDescription("A collection of managed objects providing information about tunable lasers.")

coIfXcvrLSCMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 2, 6)
)
coIfXcvrLSCMIBGroup.setObjects(
      *(("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLaserSafetyControl"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCProtocol"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCRestartMode"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCManualRestart"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCPulseLength"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCTestPulseLength"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCPulseRepetitionTime"))
)
if mibBuilder.loadTexts:
    coIfXcvrLSCMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    coIfXcvrLSCMIBGroup.setDescription("A collection of managed objects for Laser Safety Control (LSC) mechanisms such as Automatic Laser Shutdown (ALS).")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

coIfExtnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 1, 1)
)
coIfExtnMIBCompliance.setObjects(
      *(("CISCO-OPTICAL-IF-EXTN-MIB", "coIfWavelengthMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfTypeExtnMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmChannelGroupMIBGroup"))
)
if mibBuilder.loadTexts:
    coIfExtnMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    coIfExtnMIBCompliance.setDescription("The compliance statement for the Cisco Optical Interface Extensions MIB.")

coIfExtnMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 66, 3, 1, 2)
)
coIfExtnMIBCompliance2.setObjects(
      *(("CISCO-OPTICAL-IF-EXTN-MIB", "coIfWavelengthMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfTypeExtnMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfDwdmChannelGroupMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrBaseMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrTunableLaserMIBGroup"),
        ("CISCO-OPTICAL-IF-EXTN-MIB", "coIfXcvrLSCMIBGroup"))
)
if mibBuilder.loadTexts:
    coIfExtnMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coIfExtnMIBCompliance2.setDescription("The compliance statement for the Cisco Optical Interface Extensions MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OPTICAL-IF-EXTN-MIB",
    **{"CoDwdmFrequency": CoDwdmFrequency,
       "CoDwdmFrequencyOrZero": CoDwdmFrequencyOrZero,
       "ciscoOpticalIfExtnMIB": ciscoOpticalIfExtnMIB,
       "coIfExtnMIBObjects": coIfExtnMIBObjects,
       "coIfTypeExtnGroup": coIfTypeExtnGroup,
       "coIfTypeExtnTable": coIfTypeExtnTable,
       "coIfTypeExtnEntry": coIfTypeExtnEntry,
       "coIfTypeExtn": coIfTypeExtn,
       "coIfWavelengthGroup": coIfWavelengthGroup,
       "coIfWavelengthTable": coIfWavelengthTable,
       "coIfWavelengthEntry": coIfWavelengthEntry,
       "coIfDwdmFrequency": coIfDwdmFrequency,
       "coIfDwdmChannelGroup": coIfDwdmChannelGroup,
       "coIfDwdmChannelGroupTable": coIfDwdmChannelGroupTable,
       "coIfDwdmChannelGroupEntry": coIfDwdmChannelGroupEntry,
       "coIfDwdmChannelGroupMinFrequency": coIfDwdmChannelGroupMinFrequency,
       "coIfDwdmChannelGroupSpacing": coIfDwdmChannelGroupSpacing,
       "coIfDwdmChannelGroupBitmapLogic": coIfDwdmChannelGroupBitmapLogic,
       "coIfDwdmChannelGroupBitmap": coIfDwdmChannelGroupBitmap,
       "coIfXcvrGroup": coIfXcvrGroup,
       "coIfXcvrTable": coIfXcvrTable,
       "coIfXcvrEntry": coIfXcvrEntry,
       "coIfXcvrLaserAdminStatus": coIfXcvrLaserAdminStatus,
       "coIfXcvrLaserOperStatus": coIfXcvrLaserOperStatus,
       "coIfXcvrMinLaserFrequency": coIfXcvrMinLaserFrequency,
       "coIfXcvrLaserFrequencySpacing": coIfXcvrLaserFrequencySpacing,
       "coIfXcvrLaserFrequencyBitmap": coIfXcvrLaserFrequencyBitmap,
       "coIfXcvrForwardLaserControl": coIfXcvrForwardLaserControl,
       "coIfXcvrLaserSafetyControl": coIfXcvrLaserSafetyControl,
       "coIfXcvrLSCProtocol": coIfXcvrLSCProtocol,
       "coIfXcvrLSCRestartMode": coIfXcvrLSCRestartMode,
       "coIfXcvrLSCManualRestart": coIfXcvrLSCManualRestart,
       "coIfXcvrLSCPulseLength": coIfXcvrLSCPulseLength,
       "coIfXcvrLSCTestPulseLength": coIfXcvrLSCTestPulseLength,
       "coIfXcvrLSCPulseRepetitionTime": coIfXcvrLSCPulseRepetitionTime,
       "coIfExtnMIBConformance": coIfExtnMIBConformance,
       "coIfExtnMIBCompliances": coIfExtnMIBCompliances,
       "coIfExtnMIBCompliance": coIfExtnMIBCompliance,
       "coIfExtnMIBCompliance2": coIfExtnMIBCompliance2,
       "coIfExtnMIBGroups": coIfExtnMIBGroups,
       "coIfTypeExtnMIBGroup": coIfTypeExtnMIBGroup,
       "coIfWavelengthMIBGroup": coIfWavelengthMIBGroup,
       "coIfDwdmChannelGroupMIBGroup": coIfDwdmChannelGroupMIBGroup,
       "coIfXcvrBaseMIBGroup": coIfXcvrBaseMIBGroup,
       "coIfXcvrTunableLaserMIBGroup": coIfXcvrTunableLaserMIBGroup,
       "coIfXcvrLSCMIBGroup": coIfXcvrLSCMIBGroup}
)
